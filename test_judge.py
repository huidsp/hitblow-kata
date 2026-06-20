# judge() の確認用テスト（任意で使ってよい）。
# 改造して judge を変えていないか／新しい純粋関数が正しいかの確認に使える。

from hitblow import judge


def test_all_hit():
    assert judge("123", "123") == (3, 0)


def test_all_blow():
    assert judge("123", "231") == (0, 3)


def test_mix():
    assert judge("123", "132") == (1, 2)


def test_none():
    assert judge("123", "456") == (0, 0)
