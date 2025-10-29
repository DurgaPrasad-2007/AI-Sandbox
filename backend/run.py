#!/usr/bin/env python3
"""Development server runner."""

import uvicorn
from ai_sandbox.main import app

if __name__ == "__main__":
    uvicorn.run(
        "ai_sandbox.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info",
    )
