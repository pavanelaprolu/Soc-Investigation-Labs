# Evidence Handling and Documentation

## 1. Introduction

Evidence documentation is an important responsibility of a SOC analyst. It helps maintain investigation records and supports incident response activities.

## 2. Evidence Collection

The following evidence sources were reviewed:

- Authentication event logs.
- Failed login records.
- Successful authentication records.
- IOC indicators.
- Incident investigation notes.

## 3. Evidence Identification

Each evidence item was assigned a unique Evidence ID.

Examples:
- EV-001: Failed authentication records.
- EV-002: Successful authentication record.
- EV-003: Logout event.
- EV-004: Simulated IOC information.

## 4. Evidence Preservation

Recommended evidence preservation practices:

1. Preserve original log files.
2. Maintain read-only copies where appropriate.
3. Record collection timestamps and sources.
4. Calculate SHA-256 hashes for evidence integrity verification.
5. Restrict access to authorized investigation personnel.
6. Maintain an evidence access and transfer log.

Note: Cryptographic hashes were not calculated for this simulated exercise.

## 5. Evidence Integrity

Evidence integrity ensures that collected information has not been modified without authorization.

SHA-256 can be used to verify file integrity.

## 6. Chain of Custody

A chain of custody documents:

- Who collected the evidence.
- When evidence was collected.
- Where evidence was stored.
- Who accessed or transferred it.
- Whether any changes occurred.

## 7. Conclusion

Proper evidence documentation improves investigation accuracy, accountability and incident response readiness.
