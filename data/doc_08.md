SOURCE: https://docs.fluentcommerce.com/by-type/create-an-empty-workflow

# Create an empty Workflow

How-to GuideStep-by-step guides to achieve a specific scenario or setup.

Author:

Fluent Commerce

Changed on:

5 Feb 2026

## Key Points

* A new Workflow creation requires the correct permissions for the user, and a valid workflow JSON file (schema, `` `entityType` `` and statuses/rulesets).

## Steps

#### 

####

### Fluent Commerce

#### Create an empty Workflow

#### Create an empty Workflow

Before you can create a Workflow you must have a valid Workflow JSON file.  
  
A Workflow requires the following:

* a valid schema
* a valid `` `entityType` ``
* a "Create" Ruleset and "CREATED" Status for the Rulesets each `` `entityType` `` in the Workflow.

###### 

##### Workflow schema

|  |  |  |  |
| --- | --- | --- | --- |
| JSON Key | Value Type | Mandatory | Description |
| retailerId | String | YES | Id of the Retailer this Workflow applies to. |
| version | String | YES | The current version of this Workflow. The initial version is "1.0". Every time you successfully commit an update to a Workflow, the minor version will increment. Major versions can be updated manually. |
| entityType | String | YES | This field accepts the following inputs: `` `ORDER` ``, `` `LOCATION` ``, `` `FULFILMENT_OPTIONS` ``, `` `CONTROL_GROUP` ``,`` `INVENTORY_CATALOGUE` ``, `` `PRODUCT_CATALOGUE` ``, `` `VIRTUAL_CATALOGUE` ``, `` `RETURN_ORDER` `` and `` `BILLING_ACCOUNT` ``. |
| entitySubtype | String | YES | A type used to differentiate between multiple Workflows with the same `` `entityType` ``. For example, you might have two Workflows for `` `ORDER` ``, one that handles Home Delivery, and another that handles BOPIS (Buy Online, Pick up in Store)/ Click & Collect.Some entitySubtypes, such as `` `CC` `` and `` `HD` `` for `` `ORDER` ``, have functionality built into the default Web App Manifest.For ORDER workflows, the `` `entitySubtype` `` value (Order Type) must be **18 characters or fewer**, because it is used to generate the workflow name in the format `` `ORDER::entitySubtype.` `` Follow the [Workflow Naming Convention](/essential-knowledge/workflow-naming-convention) to ensure consistent and supported naming. |
| description | String | NO | Cannot be more than 300 characters. |
| versionComment | String | NO | Cannot be more than 2000 characters. |
| createdBy | String | NO | The name of the last user who changed the Workflow. |
| createdOn | String | NO | The date and time the Workflow was last changed. |
| id | String | NO |  |
| name | String | NO | The name of the Workflow. If you leave this field blank, the system will generate a name based on the following format: entityType::entitySubtype. |
| settings | Object | NO | An object of key-value pairs that can enhance the performance and functionality of your Workflow. See available [Workflow settings](/building-blocks?selectedType=setting&taxonomy__platform_knowledge_categorization=%5B%22workflow_settings%22%5D) or how to [add Settings to a Workflow](/by-type/adding-a-setting-to-a-workflow). |
| rulesets | Array | YES | The array of Rulesets in the Workflow. |
| statuses | Array | YES | The array of Statuses in the Workflow. |

###### 

##### Workflow sample

Note

The "Create" Ruleset and "CREATED" Status must use those values exactly to be valid.

```
1{
2    "retailerId": "{{retailerID}}",
3    "version": "1",
4    "entityType": "{{entityType}}",
5    "entitySubtype": "{{entitySubtype}}",
6    "description": "",
7    "versionComment": null,
8    "createdBy": "",
9    "createdOn": "",
10    "id": null,
11    "name": "{{workflowName}}",
12    "settings": {},
13    "rulesets": [
14        {
15            "name": "CREATE",
16            "description": "",
17            "type": "{{entityType}}",
18            "eventType": "NORMAL",
19            "rules": [],
20            "triggers": [
21                {
22                    "status": "CREATED"
23                }
24            ],
25            "userActions": []
26        }
27    ],
28    "statuses": [
29        {
30            "name": "CREATED",
31            "entityType": "{{entityType}}",
32            "category": "{{category}}"
33        }
34    ]
35}
```

Language: json

Name: Workflow sample