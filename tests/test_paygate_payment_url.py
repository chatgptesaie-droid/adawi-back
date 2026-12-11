from urllib.parse import parse_qs, urlsplit

from app.api.paiement import _build_paygate_payment_url


def test_paygate_payment_url_has_unique_encoded_parameters():
    payment_url = _build_paygate_payment_url(
        token="test-token",
        amount=1,
        description="Paiement de 1 FCFA",
        identifier="INV-test",
        redirect_url="http://localhost:5173/boutique",
        phone_number="97732976",
        network="FLOOZ",
    )

    query = parse_qs(urlsplit(payment_url).query)

    assert payment_url.startswith("https://paygateglobal.com/v1/page?")
    assert query == {
        "token": ["test-token"],
        "amount": ["1"],
        "description": ["Paiement de 1 FCFA"],
        "identifier": ["INV-test"],
        "url": ["http://localhost:5173/boutique"],
        "phone": ["97732976"],
        "network": ["FLOOZ"],
    }
