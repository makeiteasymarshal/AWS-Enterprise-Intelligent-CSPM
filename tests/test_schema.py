from cspm.schema import normalize_asff


def test_normalize_asff_extracts_primary_resource():
    event = {
        "Id": "finding-123",
        "Title": "Unrestricted SSH",
        "AwsAccountId": "123456789012",
        "Region": "ap-south-1",
        "Severity": {"Label": "HIGH"},
        "Resources": [{"Type": "AwsEc2SecurityGroup", "Id": "sg-123"}],
    }
    normalized = normalize_asff(event)
    assert normalized["finding_id"] == "finding-123"
    assert normalized["resource_id"] == "sg-123"
    assert normalized["severity"] == "HIGH"
