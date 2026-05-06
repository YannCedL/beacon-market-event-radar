from beacon_market_event_radar import scan_events

def test_scan_events():
    c = scan_events("Airbus")
    assert c.result["total"] > 0
    assert c.confidence > 0.8
