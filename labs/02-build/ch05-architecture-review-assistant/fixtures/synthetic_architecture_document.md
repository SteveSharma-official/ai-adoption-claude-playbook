SYNTHETIC DOCUMENT FOR LAB USE ONLY. Wattlemere Group is fictional. No real system is described.

# Customer Portal: Solution Architecture (v0.3 draft)

## D1 Overview
The customer portal lets Wattlemere Group customers view statements and update contact details. It is a public-facing web application.

## D2 Compute
The application runs on two virtual machines in a single availability zone (ap-southeast-2a) behind an application load balancer.

## D3 Data storage
Customer records are stored in a managed PostgreSQL instance. Storage encryption is not enabled on the instance. Statement PDFs are stored in an object storage bucket created with default settings.

## D4 Network
The database security group allows inbound 5432 from 0.0.0.0/0 during the migration window. The load balancer accepts traffic from the internet. No rate limiting is configured.

## D5 Access
Administrators connect over SSH directly to the virtual machines. The SSH public key and a bootstrap script are passed in instance user data.

## D6 Logging
Application logs are written to the local filesystem of each virtual machine and rotated weekly.

## D7 Backup
Nightly database snapshots are taken. The document does not state the retention period or whether restores are tested.

## D8 Third-party integrations
The portal calls a payment status API provided by a third party. Authentication to that API is described as "token based".
