"""Modul logika inti KasirPintar AI (prototipe): total, stok, login, sinkronisasi idempoten, reorder point."""
from dataclasses import dataclass
import hashlib, hmac, math, os


class InsufficientStock(Exception):
    pass


class InvalidCredentials(Exception):
    pass


@dataclass(frozen=True)
class Item:
    sku: str
    harga: int  # Rupiah per unit
    qty: int


def hitung_total(items):
    if not items:
        raise ValueError("transaksi tanpa item")
    total = 0
    for it in items:
        if it.qty <= 0 or it.harga < 0:
            raise ValueError("qty harus > 0 dan harga >= 0")
        total += it.harga * it.qty
    return total


def kurangi_stok(stok, qty):
    if qty <= 0:
        raise ValueError("qty harus > 0")
    if qty > stok:
        raise InsufficientStock(f"stok {stok} < permintaan {qty}")
    return stok - qty


def hash_password(password, salt=None, iterations=100_000):
    salt = salt or os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterations)
    return {"salt": salt, "iter": iterations, "hash": dk}


def login(record, password):
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), record["salt"], record["iter"])
    if not hmac.compare_digest(dk, record["hash"]):
        raise InvalidCredentials("email atau kata sandi salah")
    return True


class SyncServer:
    """Simulasi server: menerima transaksi secara idempoten."""

    def __init__(self, stok_awal):
        self.stok = dict(stok_awal)
        self.diproses = set()
        self.online = True

    def terima(self, trx):
        if not self.online:
            raise ConnectionError("server tidak terjangkau")
        if trx["idem_key"] in self.diproses:
            return "DUPLIKAT"
        for sku, qty in trx["items"]:
            self.stok[sku] = self.stok.get(sku, 0) - qty  # delta, bukan absolut
        self.diproses.add(trx["idem_key"])
        return "OK"


class OutboxClient:
    """Antrean transaksi lokal pada perangkat kasir."""

    def __init__(self):
        self.antrean = []

    def simpan(self, trx):
        self.antrean.append({"trx": trx, "status": "PENDING"})

    def flush(self, server):
        terkirim = 0
        for e in self.antrean:
            if e["status"] != "PENDING":
                continue
            try:
                server.terima(e["trx"])
            except ConnectionError:
                break
            e["status"] = "SYNCED"
            terkirim += 1
        return terkirim

    def pending(self):
        return sum(1 for e in self.antrean if e["status"] == "PENDING")


def titik_pesan_ulang(rata_harian, lead_time_hari, stok_pengaman):
    """Reorder point = ceil(rata-rata harian x lead time) + stok pengaman."""
    return math.ceil(rata_harian * lead_time_hari) + stok_pengaman
