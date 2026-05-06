# test du radar d'évènements Beacon
from beacon_market_event_radar.radar import scan_events

def test_scan_events():
    contract = scan_events("Airbus")
    assert contract is not None
    assert len(contract.result["events"]) >= 1
    assert len(contract.evidence) >= 1
