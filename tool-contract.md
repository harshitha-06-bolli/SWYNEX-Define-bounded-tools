# Tool Contract – Support Triage Agent

## 1. Project Overview
The Support Triage Agent processes fictional customer support cases using predefined rules.

## 2. Tool Definition

### Tool 1: Read Support Case
- Function: `read_support_case(case_id)`
- Input: Case ID
- Output: Support case details
- Permission: Read-only
- Restriction: Cannot modify or delete records.

## 3. Access Control Rules

| Role | Action | Decision |
|---|---|---|
| Agent | Read ticket | Allow read |
| Owner | Change plan | Require approval |
| Agent | Delete account | Deny |

## 4. Safety Boundaries
- Only fictional practice data is used.
- No real customer accounts are accessed.
- No unauthorized data modifications are allowed.
- Sensitive information must not be stored.

## 5. Limitations
The system uses predefined rules and sample data. It does not connect to a real support platform.