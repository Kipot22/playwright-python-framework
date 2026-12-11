import pytest

# {uid} is replaced with a unique 8-character value in the test
LOCAL_64 = "qa{uid}" + "a" * 54                                  # 2 + 8 + 54 = 64
LOCAL_65 = LOCAL_64 + "a"                                        # 65
LABEL_63 = "a" * 63
LABEL_64 = "a" * 64
DOMAIN_189 = f"{'a' * 63}.{'b' * 63}.{'c' * 57}.com"             # 64 + 1 + 189 = 254 total
DOMAIN_190 = f"{'a' * 63}.{'b' * 63}.{'c' * 58}.com"             # 255 total

VALID_EMAIL_TEMPLATES = [
    pytest.param("qa_{uid}@example.com", id="simple"),
    pytest.param("Qa{uid}@example.com", id="upper_case_in_local_part"),
    pytest.param("qa_{uid}@a.co", id="min_domain"),
    pytest.param("qa.{uid}@example.com", id="dot_in_local_part"),
    pytest.param("qa+{uid}@example.com", id="plus_tag"),
    pytest.param("qa9{uid}@example.com", id="digit_in_local_part"),
    pytest.param("qa#{uid}@example.com", id="hash_in_local_part"),
    pytest.param("qa{uid}@ex-ample.com", id="hyphen_in_domain"),
    pytest.param("qa_{uid}@mail.example.co.uk", id="subdomain"),
    pytest.param(f"{LOCAL_64}@example.com", id="local_part_64"),
    pytest.param(f"qa{{uid}}@{LABEL_63}.com", id="domain_label_63"),
    pytest.param(f"{LOCAL_64}@{DOMAIN_189}", id="total_254"),
]

INVALID_EMAILS = [
    pytest.param("", id="empty"),
    pytest.param("userexample.com", id="no_at_sign"),
    pytest.param("user@", id="no_domain"),
    pytest.param("@example.com", id="no_local_part"),
    pytest.param("user@@example.com", id="double_at"),
    pytest.param("user name@example.com", id="space_inside"),
    pytest.param(".qa{uid}@example.com", id="dot_at_start"),
    pytest.param("qa{uid}.@example.com", id="dot_at_end"),
    pytest.param("qa..{uid}@example.com", id="double_dot_in_local_part"),
    pytest.param("user@example", id="no_top_level_domain"),
    pytest.param("qa{uid}@-example.com", id="hyphen_at_domain_start"),
    pytest.param(f"{LOCAL_65}@example.com", id="local_part_65"),
    pytest.param(f"qa{{uid}}@{LABEL_64}.com", id="domain_label_64"),
    pytest.param(f"{LOCAL_64}@{DOMAIN_190}", id="total_255"),
]