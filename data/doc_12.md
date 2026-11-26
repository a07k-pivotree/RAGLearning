SOURCE: https://docs.fluentcommerce.com/building-blocks/inventory-catalogue-workflow-template

# Inventory Catalog Workflow Template

WorkflowWorkflow overview

Changed on:

5 Nov 2026

## Overview

This is the Reference Inventory Catalog Workflow provided as part of the [Inventory Reference Module](/building-blocks/inventory-reference-module).Fluent Commerce provides `` `fc-workflow-inventory-catalogue.json` `` file that can be imported directly into any Retailer setup to use the Reference Workflow template. It is also possible to update and configure Workflows to fit your specific client requirements using our [OMX Workflow Framework](/essential-knowledge/workflow-framework-overview).The [Inventory Module Getting Started Guide](/essential-knowledge/inventory-module-getting-started-guide) defines configuration capabilities for the Reference Inventory Workflows.

|  |  |
| --- | --- |
| Domain Area: | Inventory |

## Interface Contract

[###### Inventory Catalogue Workflow Interface Contracts](https://docs.fluentcommerce.com/building-blocks/inventory-catalogue-workflow-interface-contracts)

## Package

[###### Inventory Reference Module

The Inventory Reference Module is the foundation for inventory related implementations. It provides reference Workflows for **inventory ingestion** and **processing**. Extensible by design, use this Module as a base to build a solution to the needs of your customers.The Inventory Module includes the following areas:

* Product Catalog workflow
* Inventory Catalog workflow
* Control Group workflows
* Virtual Catalog workflows](https://docs.fluentcommerce.com/building-blocks/inventory-reference-module)

## Diagram

## Features

[###### Fulfilment inventory management

Tracks and updates stock levels at every stage of the order lifecycle. By automatically adjusting stock pools during reservations, sales, and cancellations, the platform prevents overselling and keeps inventory accurate across channels.

* **Reduces Cancellations:** Reserving stock at checkout ensures you only sell what you can physically deliver.
* **Maximizes Sales Velocity:** Reclaims canceled or short-picked items instantly, returning them to digital shelves.
* **Improves Inventory Clarity:** Connects store actions with online calculations to eliminate stock gaps.](https://docs.fluentcommerce.com/by-type/fulfilment-inventory-management)

[###### Inventory Batch processing

Processes and optimizes high-volume inventory adjustments from thousands to millions of daily updates. Leveraging specialized data pre-processing and automated calculation engines, this architecture stabilizes system performance and maintains an accurate availability picture across all selling channels.](https://docs.fluentcommerce.com/by-type/inventory-batch-processing)

## Detailed Technical Description

## Version History

### See previous versions

2024-07-04

### 1.0

The corresponding Inventory Module version is 1.3.0.

2023-04-12

### 1.2.0

Reference Workflow

## Related content

[###### Inventory Interface

The Inventory interface of the Fluent Web app provides comprehensive inventory management capabilities:

* Inventory visibility
* Inventory allocation
* The total quantity of stock for a specific item (stock on hand(SOH)) and the status of that inventory
* Available to promise inventory levels
* Inventory buffers to reduce overselling of products](https://docs.fluentcommerce.com/essential-knowledge/inventory-interface)

[###### Inventory Reference Module

The Inventory Reference Module is the foundation for inventory related implementations. It provides reference Workflows for **inventory ingestion** and **processing**. Extensible by design, use this Module as a base to build a solution to the needs of your customers.The Inventory Module includes the following areas:

* Product Catalog workflow
* Inventory Catalog workflow
* Control Group workflows
* Virtual Catalog workflows](https://docs.fluentcommerce.com/building-blocks/inventory-reference-module)

[###### Inventory Module Getting Started Guide

The Inventory Reference Module is the foundation for inventory-related implementations. It provides reference Workflows for inventory ingestion and processing. Extensible by design, use this Module as a base to build a solution to your customers' needs.](https://docs.fluentcommerce.com/essential-knowledge/inventory-module-getting-started-guide)

**Workflow Template Versioning**The version 1.0 is relevant for the initial Workflow template installation.In case the Workflow already exists for a particular Retailer, the version will be upgraded: x.x -> x.(x+1).

### 2026-11-09

### 1.0

**Key Changes**:

* Ruleset Triggers are aligned across all `` `INVENTORY_CATALOGUE` `` Rulesets:
  + `` `UpdateInventoryQty` `` Ruleset now triggers on `` `CREATED` ``, `` `ACTIVE` `` and `` `INACTIVE` `` (previously no Triggers)
  + `` `SendToInventoryPositionLevel` `` Ruleset now triggers on `` `CREATED` ``, `` `ACTIVE` `` and `` `INACTIVE` `` (previously `` `CREATED` ``, `` `ACTIVE` ``, `` `OUT_OF_STOCK` `` and `` `AT_RISK` ``)

The corresponding Inventory Module version is 2.3.1.

2025-02-18

### 1.0

**Key Changes**:

* Any Type of Inventory Quantity can be created or updated via the Inventory Batch due to:
  + Replacement of the [`` `LoadInventoryPosition` `` Rule](/building-blocks/loadinventoryposition) with the new [`` `LoadInventoryPositionData` ``](/building-blocks/loadinventorypositiondata)
  + Update of the `` `CheckInventoryPositionExists` `` Ruleset, now leading to:
    - `` `BatchInventoryPositionCreate` `` Ruleset, where the [`` `CreateInventoryQuantity` ``](/building-blocks/createinventoryquantity) Rule has been removed. The new [`` `UpsertInventoryQuantity` `` Rule](/building-blocks/upsertinventoryquantity) has been added right after within the new Ruleset of the same name
    - Or directly to the refined `` `BatchInventoryPositionUpdate` `` Ruleset as the `` `CheckInventoryQuantityExists` `` Ruleset has been removed, including its Rules:
      * [`` `ForwardIfInventoryQuantityOfTypeNotExists` ``](/building-blocks/forwardifinventoryquantityoftypenotexists)
      * [`` `ForwardIfInventoryQuantityOfTypeExists` ``](/building-blocks/forwardifinventoryquantityoftypeexists)
  + Update of the `` `BatchInventoryPositionUpdate` `` Ruleset with:
    - The new [`` `UpsertInventoryQuantity` `` Rule](/building-blocks/upsertinventoryquantity) replacing the [`` `UpdateInventoryQuantity` ``](/building-blocks/updateinventoryquantity) one
    - A set of "IfProperty..." Rules determining the path for Inventory Quantity update based on its Type:
      * With the deactivation of related Inventory Quantities of other Types (e.g., `` `SALE` ``, `` `CORRECTION` ``, `` `DELTA` ``), achieved with the new `` `DeactivateRelatedInventoryQuantities` `` Ruleset (i.e., `` `LAST_ON_HAND` `` update logic)
      * Or without the deactivation (i.e., updating a target Inventory Quantity only)
* Correct `` `onHand` `` calculation is ensured when Inventory is loaded before the Product with the `` `CREATED` `` Trigger:
  + Added to the following Rulesets:
    - `` `BatchInventoryPositionUpdate` ``
    - `` `CalculateOnHand` ``
    - `` `CheckOnHandChanged` ``
    - `` `UpdateOnHand` ``
  + Removed from the `` `NotifyVirtualCatalogues` `` Ruleset (Virtual Position(s) is not created until the corresponding Inventory Position gets the `` `ACTIVE` `` Status)
* `` `INVENTORY_UPDATE` `` Ruleset is removed as the [Direct Inventory Updates](/by-type/how-to-use-direct-inventory-updates) have been deprecated.

**Note:**

* An upgrade to the [Core Reference Module 2.0.0](/release-notes/core-module-2-0-0-refined-rules-and-reduced-log-actions)+ is mandatory for correct Reference Inventory Catalog Workflow functioning.

The corresponding Inventory Module version is 2.2.0.

2024-10-28

### 1.0

**Key Changes**:

* “Deactivate” Rulesets have been removed:
  + `` `DeactivateIC` ``
  + `` `DeactivateIP` ``
  + `` `DeactivateIQ` ``
* `` `CalculateOnHandForFulfilment` `` Ruleset has been replaced with a generic `` `CalculateOnHand` `` one.
* `` `UpdateOnHandForFulfilment` `` Ruleset has been removed.
* [`` `NotifyVirtualCatalogueOnNetworkMatch` ``](/building-blocks/notifyvirtualcatalogueonnetworkmatch) Rules have been replaced with the new [`` `NotifyVirtualCataloguesByRefsOnNetworksMatch` ``](/building-blocks/notifyvirtualcataloguesbyrefsonnetworksmatch) Rule for the `` `NotifyVirtualCatalogues` `` Ruleset.
* [`` `UpdateInventoryQuantitiesStatus` ``](/building-blocks/updateinventoryquantitiesstatus) Rule has been removed from the `` `BatchInventoryQuantityCreate` `` Ruleset.

The corresponding Inventory Module version is 2.1.0.

2024-09-19

### 1.0

Control Group(s) assignment to an Inventory Catalog and [Bulk Threshold Controls configuration](/by-type/configure-bulk-threshold-controls-to-manage-inventory-and-virtual-positions-statuses) are mandatory for correct Workflow functioning.The corresponding Inventory Module version is 2.0.0.