from cspm.risk import evaluate_policy, score_finding


def test_critical_security_group_is_high_score():
    finding = {"severity": "CRITICAL", "resource_type": "AwsEc2SecurityGroup"}
    assert score_finding(finding) == 100


def test_policy_fails_closed_by_default():
    finding = {"severity": "HIGH", "resource_type": "AwsEc2SecurityGroup"}
    result = evaluate_policy(finding, {})
    assert result["decision"] == "MANUAL_REVIEW"
    assert result["execute"] is False
    assert result["requires_approval"] is True


def test_enabled_policy_only_proposes_not_executes():
    finding = {"severity": "CRITICAL", "resource_type": "AwsEc2SecurityGroup"}
    result = evaluate_policy(finding, {
        "enabled": True,
        "minimum_score": 70,
        "allowed_resource_types": ["AwsEc2SecurityGroup"],
    })
    assert result["decision"] == "PROPOSE"
    assert result["execute"] is False
