SOURCE: https://docs.fluentcommerce.com/essential-knowledge/workflows-and-workflow-builder

# Workflows and Workflow Builder

Essential knowledgeCore knowledge to understand Fluent Commerce

Intended Audience:

Technical User

Author:

Fluent Commerce

Changed on:

10 June 2026

## Overview

Workflows are accessed through the Workflow Builder through a Web App like Fluent Store.  Here, users can view, modify and create workflows and user actions.

## Key points

* A **Workflow** defines the logical flow or lifecycle of a top-level entity within a domain
* Workflows consist of **Rules** that represent a single building block for logic and have a single purpose.
* Rules join together to form **Rulesets** that execute a specific piece of business logic (e.g., a particular task).
* Workflows are accessed through the **Workflow Builder** via a Web App Like Fluent OMS.
* The Home Delivery (HD) Workflow defines the lifecycle for order fulfilment including its phases, entities, states and the rulesets that govern progression through each stage.

##### Relationship between Workflows, Rules and Rulesets

###### Workflow

A **Workflow** defines the logical flow or lifecycle of a top-level entity within a domain.  For example, the Order Management domain has a top-level entity of *Order*. An Order also has sub-entities (e.g. *`` `OrderItem` ``*) that have specific relevance to the Order at various stages within its lifecycle, which typically involves a number of stages in which the entity moves. 

###### Rules

Workflows consist of **Rules**thatrepresent a single building block for logic and have a single purpose.  Rules may produce a single Action or send an Event and can be easily configured and reused.Examples:

* Send an email
* Notify a Warehouse Management System (WMS) of a fulfilment request.
* Updating data on an Entity.

###### Rulesets

To better understand this concept, think of Lego bricks that can be connected in various ways to form **Rulesets**. You can create different outcomes by arranging the Lego bricks in different configurations. A single Lego block is not useful on its own, but when combined with others, it can execute a specific piece of logic, which can be used to perform a particular task within a business process.

#### 

#### Home Delivery (HD) Workflow

Home Delivery Workflow is one such example of a default workflow provided by Fluent Commerce.   Note that each entity type has its own workflow.  Each workflow has phases the entity will flow through, from beginning to completion. For instance, a default order workflow usually includes four phases: 

* Booking
* Fulfilment
* Delivery
* Done/Complete.

Each phase may consist of one or multiple statuses. For example:

* Booked, Awaiting Payment, Check Fraud
* Picking, Packing, Fulfilled
* Awaiting Delivery, Delivered
* Complete, Cancel.

###

## Related content

[###### Working with Workflows

You will learn about key Workflow concepts and the Workflow Builder](https://docs.fluentcommerce.com/essential-knowledge/working-with-workflows)

[###### Order Management Experience (OMX)

In this lesson, we'll discuss Fluent*OMX*, which stands for *Order Management Experience*. We'll be introducing concepts such as Fluent workflow and UI configuration and customization.](https://docs.fluentcommerce.com/essential-knowledge/order-management-experience-omx)

### Fluent Commerce

#### Read more about workflows

This section contains articles explaining how workflows orchestrate end to end business processes in Fluent Commerce. They cover how entities like Orders, Payments and customers progress through lifecycle states driven by rules, rulesets and event based execution.

[Inventory Catalog Workflow Template](https://docs.fluentcommerce.com/building-blocks/inventory-catalogue-workflow-template)

[Location Workflow Templates](https://docs.fluentcommerce.com/building-blocks/location-workflow-templates)

[Explore This Category](/explore-categories/n6982e48f_e670_01a2_e7f1_8835ede56fff)