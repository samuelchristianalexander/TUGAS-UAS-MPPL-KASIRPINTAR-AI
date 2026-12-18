import pytest
from kasir_core import (Item, hitung_total, kurangi_stok, hash_password, login,
                        InsufficientStock, InvalidCredentials, SyncServer,
                        OutboxClient, titik_pesan_ulang)


def test_UT01_hitung_total_tiga_item():
    items = [Item("A", 5000, 2), Item("B", 12500, 1), Item("C", 3000, 3)]
    assert hitung_total(items) == 31500


def test_UT02_kurangi_stok_jual_2_dari_10():
    assert kurangi_stok(10, 2) == 8


def test_UT03_login_kata_sandi_salah_ditolak():
    rec = hash_password("rahasia123")
    assert login(rec, "rahasia123") is True
    with pytest.raises(InvalidCredentials):
        login(rec, "salah")


def test_UT04_jual_melebihi_stok_ditolak():
    with pytest.raises(InsufficientStock):
        kurangi_stok(3, 5)


def test_UT05_sinkron_idempoten_tidak_mengurangi_stok_dua_kali():
    s = SyncServer({"A": 10})
    trx = {"idem_key": "k-1", "items": [("A", 2)]}
    assert s.terima(trx) == "OK"
    assert s.terima(trx) == "DUPLIKAT"
    assert s.stok["A"] == 8


def test_UT06_antrean_offline_tersinkron_tanpa_data_ganda():
    s = SyncServer({"A": 10}); s.online = False
    c = OutboxClient()
    c.simpan({"idem_key": "k-1", "items": [("A", 2)]})
    c.simpan({"idem_key": "k-2", "items": [("A", 1)]})
    assert c.flush(s) == 0 and c.pending() == 2  # offline: tetap antre
    s.online = True
    assert c.flush(s) == 2 and c.pending() == 0
    assert c.flush(s) == 0  # flush ulang tidak mengirim lagi
    assert s.stok["A"] == 7


def test_UT07_titik_pesan_ulang():
    assert titik_pesan_ulang(12.4, 3, 9) == 47  # ceil(37.2) + 9


@pytest.mark.parametrize("qty", [0, -1])
def test_UT08_validasi_qty_tidak_valid(qty):
    with pytest.raises(ValueError):
        kurangi_stok(10, qty)
