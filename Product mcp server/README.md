# Product MCP Server

This project implements a simple **Model Context Protocol (MCP) server** using **FastMCP**, **Pydantic**, and **Uvicorn**.  
It exposes three tools:

- **Add Product**
- **Search Product**
- **Get Product by ID**

Products are stored in an **in-memory database**, making this ideal for demos, prototyping, or integrating with an MCP-compatible AI agent.

---

## Features

-   FastMCP-based MCP server  
-   Tool functions to:
  - Add a new product  
  - Search products by name or category  
  - Retrieve product details by ID  
-   Simple in-memory storage  
- ⚡ Runs over HTTP using Uvicorn  

##   Installation

### 1. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```
### 2. Install dependencies
```bash
pip install -r requirements.txt
```
##   Running the Server

Start the MCP server:
```bash
python main.py
```


The server will start on:
```bash
http://localhost:8000
```