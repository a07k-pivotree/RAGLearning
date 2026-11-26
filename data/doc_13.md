SOURCE: https://docs.fluentcommerce.com/by-type/add-a-new-order-and-fulfillment-type-to-fluent-store

# Add a new order and fulfillment type to Fluent Store

How-to GuideStep-by-step guides to achieve a specific scenario or setup.

Author:

Fluent Commerce

Changed on:

10 Sept 2024

## Key Points

* Understanding the default Order and Fulfilment Types
* Users with SETTING\_VIEW, SETTING\_CREATE, and SETTING\_UPDATE permissions can add new order and fulfilment types to Fluent Store.
* A guide to add a new Order Type to customise the Fluent Store
* A guide to adding a new Fulfilment Type to customise the Fluent Store

## Steps

### Fluent Commerce

Overview

This document helps to extend Fluent Store with new order and fulfilment types

#### Default Order and Fulfilment Types

In the [reference solution](/essential-knowledge/getting-started-configuring-fluent-store), Fluent Store supports two order types:

* Home Delivery (HD)
* Click and Collect (CC)

and the following fulfilment types:

* HD\_PFDC
* HD\_PFS
* CC\_PFDC
* CC\_PFS
* STC
* SFDC

#### Permissions

Users with `` `SETTING_VIEW` ``, `` `SETTING_CREATE` ``, and `` `SETTING_UPDATE` `` permissions can add new order and fulfilment types to Fluent Store.

#### Add a new Order Type

In case an order of newly created (custom) order type has Home Delivery or Click and Collect fulfillments the following settings should be created or updated on the Account level:

* `` `fc.mystique.manifest.store.fragment.customer.collections` ``
* `` `fc.mystique.manifest.store.fragment.carrier.collections` ``
* `` `fc.mystique.manifest.store.fragment.uncollected` ``

If the settings mentioned above do not exist in Fluent OMS, we suggest taking reference fragments, copying JSON into a setting, and then extending it with a new order type or order and fulfillment type. To get the reference manifest, check the [Override Default Manifest](/by-type/overriding-the-default-manifest) guide.**Use Case 1**. Orders of custom order type have **Home Delivery fulfillments** which are being shipped to a customer.The setting `` `fc.mystique.manifest.store.fragment.customer.collections` `` should be extended with new order type, e.g.**Use Case 2**. Orders of custom order type have **Click and Collect fulfillments** which are being shipped from the fulfilling store to the customer's pick up location.The setting `` `fc.mystique.manifest.store.fragment.carrier.collections` `` should be extended with new order type:**Use Case 3**. Uncollected orders of custom order type should be managed in Store.The setting `` `manifest.store.fragment.uncollected` `` should be extended with the new order type. Please, check the image below in the Add a new Fulfilment Type section.

#### Add a new Fulfilment Type

The setting `` `manifest.store.fragment.uncollectedshould` `` be extended with newly created fulfillment types to allow processing a new fulfillment type in Fluent Store.