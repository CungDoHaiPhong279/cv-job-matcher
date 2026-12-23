"""Test tạm: chỉ kiểm tra khung dự án chạy được. Xóa khi đã có test thật."""


def test_import_cvmatch():
    import cvmatch

    assert cvmatch.__name__ == "cvmatch"
