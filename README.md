# MCP AI Governance Pilot

This repository demonstrates a minimal Model Context Protocol server for AI project governance.

It was created as a practical mini-project after completing the Anthropic MCP course on Coursera.

## Goal

The goal is to show how MCP can expose project artifacts as reusable AI-accessible capabilities:

- Resources provide readable project context.
- Tools perform controlled governance checks.
- Prompts provide reusable stakeholder briefing templates.

## MCP capabilities

### Resources

- project://documents
- project://documents/{doc_id}
- project://risk-register

### Tools

- check_required_documents
- classify_project_risk

### Prompts

- prepare_stakeholder_brief

## Architecture

AI Client
  -> MCP Client
    -> MCP Server
      -> Project documents, risk register, governance checks

## Safety position

This pilot is read-only by default.

It does not modify files, repositories, tickets, databases, or production systems.

Write actions are intentionally excluded from the first version.

## Run with MCP Inspector

Command:

    mcp dev src\mcp_ai_governance_pilot\server.py

Then test:

- list resources;
- read project://documents;
- read project://documents/validation_summary.md;
- read project://risk-register;
- call check_required_documents;
- call classify_project_risk;
- get prompt prepare_stakeholder_brief.

## Local tests

Command:

    pytest

## Why MCP?

MCP reduces duplicated AI integration code by separating AI clients from service-specific logic.

Instead of building custom integrations inside each AI assistant, an MCP server exposes reusable capabilities through a common protocol.

## Project status

Current status: initial MCP server implementation in progress.

Next steps:

- run unit tests;
- start MCP Inspector;
- validate resources, tools, and prompts;
- capture screenshots;
- commit the first working version.

## Repository purpose

This repository is designed as a small professional demonstration project for LinkedIn and GitHub.

It shows that MCP can be used not only as a connector pattern, but also as a governance layer for controlled AI access to project context.