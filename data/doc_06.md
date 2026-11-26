SOURCE: https://docs.fluentcommerce.com/essential-knowledge/workflow-naming-convention

# Workflow Naming Convention

Essential knowledgeCore knowledge to understand Fluent Commerce

Intended Audience:

Technical User

Author:

Fluent Commerce

Changed on:

5 Feb 2026

## Overview

The Workflow Naming Convention is a set of guidelines recommended for Orchestrated Entity Types in the Fluent Order Management System. This convention will help you:

* Apply best practices for naming entities to achieve better implementation standards;
* Make names consistent and ensure that names are recognisable and can be supported in the future;
* Avoid unexpected system behaviour and decrease the likelihood of error because of incorrect symbol or space usage.

## Key points

* The Naming Best Practice of workflow rule and ruleset.

#### Naming Best Practice

* Orchestrated Entities Types are named consistently
* Use intuitive, familiar terminology where possible
* Orchestrated Entities Type names should be short and descriptive (no more than 25 characters)

* Use only Latin uppercase and lowercase letters (A-Za-z), and numbers, as defined in ISO/IEC 646
* Orchestrated Entities Types names are case sensitive, e.g., "CLICK\_COLLECT" and "click\_collect" are two different Types
* Use uppercase letters and underscores (uppercase snake) for word separation, e.g., MY\_ORDER\_TYPE

##### Not Recommended:

* Unclear, vague words or abbreviations that are not commonly understood
* Regionally specific terms and phrases can be spelled differently in different versions of English (for example, fulfillment and fulfilment)

##### Not Supported:

* Symbol characters: < > \ / | " ? [ ] ; = + & $ α β
* Any letters, not defined in ISO/IEC 646  as part of the name, e.g., ü, ä, ß
* Spaces are not supported. We recommend using underscores (\_) instead, e.g., use `` `MY_CUSTOM_TYPE` `` and not `` `MY CUSTOM TYPE` ``

#### Example Names: Order Types

Consider the following examples when you create a new Order Type.

* `` `ONLINE_HD` `` - standard eCommerce order type with the home delivery method
* `` `ONLINE_CC` `` - standard eCommerce order type with the click-and-collect delivery method
* `` `TRANSFER` `` - orders for moving stock from store to store

### Fluent Commerce

Order Type Length Limit (ORDER Workflows)

When you define an Order Type, keep the value **18 characters or fewer**.   
Order Types are used as part of the workflow identifier (for example, `` `ORDER::MY_TYPE` ``), so longer values may prevent the correct workflow from being applied.

Workflow Naming Convention