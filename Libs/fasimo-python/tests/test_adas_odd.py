def test_odd_multi_positive():
    from fasimo.vehicle import ODD, ODDRule

    teststate = True

    odd = ODD("test_odd")
    rule1 = ODDRule("rule1", None, lambda _: teststate)
    rule2 = ODDRule("rule2", None, lambda _: True)
    odd.add_positive(rule1)
    odd.add_positive(rule2)

    assert odd.is_satisfied() is True

    teststate = False
    assert odd.is_satisfied() is False

def test_odd_multi_negative():
    from fasimo.vehicle import ODD, ODDRule

    teststate = False

    odd = ODD("test_odd")
    rule1 = ODDRule("rule1", None, lambda _: teststate)
    rule2 = ODDRule("rule2", None, lambda _: False)
    odd.add_negative(rule1)
    odd.add_negative(rule2)

    assert odd.is_satisfied() is True

    teststate = True
    assert odd.is_satisfied() is False

def test_odd_mixed():
    from fasimo.vehicle import ODD, ODDRule

    posstate = True
    negstate = False

    odd = ODD("test_odd")
    posrule = ODDRule("posrule", None, lambda _: posstate)
    negrule = ODDRule("negrule", None, lambda _: negstate)
    odd.add_positive(posrule)
    odd.add_negative(negrule)

    assert odd.is_satisfied() is True

    negstate = True
    assert odd.is_satisfied() is False

    negstate = False
    posstate = False
    assert odd.is_satisfied() is False