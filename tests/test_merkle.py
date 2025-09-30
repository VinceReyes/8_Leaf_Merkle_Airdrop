from script.make_merkle import DEFAULT_AMOUNT
from eth_account._utils.signing import sign_message_hash
from eth_keys.datatypes import PrivateKey
from eth_utils import to_bytes

proof = [
    bytes.fromhex("8ebcc963f0588d1ded1ebd0d349946755f27e95d1917f9427a207d8935e04d4b"),
    bytes.fromhex("e5ebd1e1b5a5478a944ecab36a9a954ac3b6b8216875f6524caa7a1d87096576"),
    bytes.fromhex("d77c1fb9845920de51fa63911f0478656c7950248a0a7c97da240b2bad3edfd8")
]

def test_user_can_claim(merkle, token, user):
    starting_token_balance = token.balanceOf(user.address)
    
    message_hash = merkle.get_message_hash(user.address, DEFAULT_AMOUNT)
    v, r, s, _ = sign_message_hash(PrivateKey(user.key), message_hash)

    merkle.claim(
        user.address,
        DEFAULT_AMOUNT,
        proof,
        v,
        to_bytes(r),
        to_bytes(s)
    )

    ending_balance = token.balanceOf(user.address)

    assert ending_balance == (starting_token_balance + DEFAULT_AMOUNT)