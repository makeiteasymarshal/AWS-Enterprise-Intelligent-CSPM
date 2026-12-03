-- Update database/table names after Glue Catalog provisioning.
SELECT
  account_id,
  region,
  severity,
  COUNT(DISTINCT finding_id) AS finding_count
FROM cspm_curated.findings
WHERE record_state = 'ACTIVE'
GROUP BY account_id, region, severity
ORDER BY
  CASE severity
    WHEN 'CRITICAL' THEN 1
    WHEN 'HIGH' THEN 2
    WHEN 'MEDIUM' THEN 3
    WHEN 'LOW' THEN 4
    ELSE 5
  END,
  finding_count DESC;
