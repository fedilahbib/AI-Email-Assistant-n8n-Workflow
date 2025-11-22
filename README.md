# AI Email Assistant -- n8n Workflow

##  Overview

This project contains an **AI-powered email assistant** built using
**n8n** and **LangChain**.
Its purpose is to automatically:

-   Read incoming Gmail messages
-   Classify the email (Order, Tech Support, Others)
-   Use an AI agent to generate a professional reply
-   Optionally trigger an MCP tool (e.g., add an order)
-   Send the final email reply back to the sender
-   Send alerts to Slack (optional)

This workflow uses OpenAI for language processing, LangChain for agent
logic, and Gmail as both the trigger and reply channel.

##  Features

### **1. Gmail Trigger**

Automatically polls the mailbox and processes new incoming emails.

### **2. Email Classification**

Uses LangChain Text Classifier node to categorize emails into: - ORDER
- TECH_SUPPORT
- OTHERS

### **3. AI Email Agent**

A LangChain Agent that: - Analyzes the email content
- Extracts order details
- Calls an MCP tool
- Drafts a professional email response

### **4. Slack Alerts (Optional)**

Send alerts to a Slack channel.

### **5. Automated Gmail Reply**

Sends the AI-generated response back to the original sender.

##   Credentials Required

To run this workflow, configure the following credentials inside n8n:

-   Gmail OAuth2
-   Slack API (optional)
-   OpenAI API Key
-   MCP server endpoint

**No credentials are included in this project.**

##  Files Included

  File                                  Description
  ------------------------------------- ------------------------
  `AI_email_assistant_sanitized.json`   Sanitized n8n workflow

##  How to Use

### 1. Import the Workflow

    Settings → Import from File → Select AI_email_assistant_sanitized.json

### 2. Configure Credentials

Inside n8n, connect: - OpenAI API
- Gmail OAuth2
- Slack API
- MCP endpoint

### 3. Replace Placeholder Values

Search in the workflow for: - `REPLACE_WITH_YOUR_ENDPOINT`

Replace it with your MCP server URL.

### 4. Activate the Workflow

Once everything is configured, toggle **Activate**.
