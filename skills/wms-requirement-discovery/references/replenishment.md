# Replenishment

Replenishment moves stock within an operation to make it available where work occurs, typically picking or assembly. Confirm that meaning; interfacility transfer and supplier purchasing have different lifecycles.

## Questions that change behavior

- Trigger: order demand, minimum/maximum levels, production needs, manual request or a combination? Which products, locations and demand horizon are eligible?
- Quantity: how are usable destination stock, existing reservations and incoming moves counted? Avoid counting the same demand or stock twice.
- Source: usable stock, rotation, accessibility, partial versus whole handling units, held stock, competing demand and source priority.
- Destination: product/location compatibility, capacity, lot mixing, occupied locations and what happens when no valid destination exists.
- Execution: assignment or self-claim, required verification, quantity changes, inaccessible stock, substitute source, skip/release and supervisor resolution.
- Completion: what quantity actually moved, when it becomes usable, what identity and commitments persist, and how retries are handled.
- Downstream work: does picking or assembly wait for replenishment, or can managers release it independently? Neither policy is universal.

## Arithmetic example, only after agreeing on the policy

With minimum 20, maximum 60 and usable stock 12, an illustrative top-up is 48. If an open move already brings 10, the additional need is 38 under a policy that nets incoming moves. After creating 38 more, repeating the unchanged calculation should not create more work. Confirm how shortages, partial completion and cancellations reopen demand.

Do not assume minimum/maximum is allowed only for dry products, cold products require whole pallets, workers cannot substitute pallets, or open replenishment always blocks wave release. These are business choices to discover.

Capture who maintains thresholds, schedules and eligibility conditions as business responsibilities. Do not select a scheduler, locking implementation or database model.
