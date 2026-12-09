SYNTHETIC STANDARD FOR LAB USE ONLY. Wattlemere Group is fictional.

# Wattlemere Cloud Security Architecture Standard (synthetic, v1.0)

- S1 Availability: production workloads run across at least two availability zones.
- S2 Encryption at rest: all data stores holding customer data have encryption at rest enabled.
- S3 Rate limiting: public-facing endpoints enforce rate limiting.
- S4 Centralised logging: application and security logs are shipped to the central logging platform within five minutes.
- S5 Administrative access: administrative access uses a bastion or managed session service; direct SSH from the internet is not permitted.
- S6 Object storage: buckets block public access and use least-privilege bucket policies.
- S7 Database network: database security groups allow inbound traffic only from named application security groups.
- S8 Edge protection: public-facing applications sit behind a web application firewall.
- S9 Backup: backups have a defined retention period and restores are tested at least quarterly.
- S10 Third-party credentials: credentials for third-party services are stored in a secrets manager and rotated.
