import pytest
from helpers.common import runit

def test_A(shared_state):
    runit('A')
    assert True

def test_B(shared_state):
    runit('B')
    assert True

def test_C(shared_state):
    runit('C')
    assert True

def test_D(shared_state):
    runit('D')
    assert True

def test_E(shared_state):
    runit('E')
    assert True

def test_F(shared_state):
    runit('F')
    assert True

@pytest.mark.order(after='test_B')
def test_G(shared_state):
    runit('G')
    assert True

@pytest.mark.order(after='test_B')
def test_H(shared_state):
    runit('H')
    assert True 

@pytest.mark.order(after='test_B')
def test_I(shared_state):
    runit('I')
    assert True 

@pytest.mark.order(after='test_D')
def test_J(shared_state):
    runit('J')
    assert True

@pytest.mark.order(after='test_D')
def test_K(shared_state):
    runit('K')
    assert True

@pytest.mark.order(after='test_G')
def test_L(shared_state):
    runit('L')
    assert True

@pytest.mark.order(after='test_H')
def test_M(shared_state):
    runit('M')
    assert True

@pytest.mark.order(after='test_H')
def test_N(shared_state):   
    runit('N')
    assert True

@pytest.mark.order(after='test_K')
def test_O(shared_state):
    runit('O')
    assert True

@pytest.mark.order(after='test_K')
def test_P(shared_state):
    runit('P')
    assert True

@pytest.mark.order(after='test_M')
def test_Q(shared_state):
    runit('Q')
    assert True

@pytest.mark.order(after='test_M')
def test_R(shared_state):
    runit('R')
    assert True

@pytest.mark.order(after='test_P')
def test_S(shared_state): 
    runit('S')
    assert True

@pytest.mark.order(after='test_R')
def test_T(shared_state):
    runit('T')
    assert True
