# Process Map – Digital Workflow Automation

## End-to-End Workflow (Text Flowchart)

```
┌─────────────────┐
│  REQUEST SUBMIT │  ← Stakeholder submits request via web form / email
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  CLASSIFICATION │  ← Auto-classify by type, priority, department
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│     ROUTING     │  ← Route to correct team based on classification
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   PROCESSING    │  ← Team handles the request
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  STATUS UPDATE  │  ← Auto-update status tracker
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  NOTIFICATION   │  ← Notify stakeholder of completion
└─────────────────┘
```

## Swimlane View

| Step | Requestor | System | Team | Manager |
|------|-----------|--------|------|---------|
| 1. Submit Request | ✔ | | | |
| 2. Classify | | ✔ | | |
| 3. Route | | ✔ | | |
| 4. Process | | | ✔ | |
| 5. Update Status | | ✔ | | |
| 6. Notify | | ✔ | | |
| 7. Review & Close | | | | ✔ |

## Decision Points
- D1: Is request complete? → If No → Return to requestor
- D2: Is classification correct? → If No → Manual review
- D3: SLA met? → If No → Escalate to manager

## Process Metrics
- Average processing time: Target < 2 business days
- Classification accuracy: Target > 95%
- SLA compliance: Target > 90%
- Stakeholder satisfaction: Target > 4.5/5
