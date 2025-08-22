BASE_CONTEXT = {
    "project": "Bank Agent - Mini Project",
    "purpose": "Assist user with common bank tasks (transfer, balance query, slip generation).",
    "guards": {
        "max_transfer": 1000000,
        "sensitive_fields": ["password", "cvv"]
    }
}
