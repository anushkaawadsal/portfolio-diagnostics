import json

with open('category_skus.json') as f:
    skus = json.load(f)

assert len(skus) == 600, f"Expected 600 SKUs, got {len(skus)}"

zombies = []
gems = []

for s in skus:
    margin = s['margin_per_unit']
    months_listed = s['months_listed']
    monthly_units = s['monthly_units']
    days_inv = s['days_of_inventory']
    rating = s['avg_rating']
    repeat = s['repeat_purchase_rate_pct']

    # ZOMBIE: negative margin, listed > 3 months, < 50 units/month, > 60 days inventory
    is_zombie = (
        margin < 0 and
        months_listed > 3 and
        monthly_units < 50 and
        days_inv > 60
    )

    # HIDDEN GEM: margin% > 30, rating > 4.0, 10-100 units/month, repeat > 40%
    is_gem = (
        s['margin_pct'] > 30 and
        rating > 4.0 and
        10 <= monthly_units <= 100 and
        repeat > 40
    )

    if is_zombie:
        drag = abs(margin) * monthly_units
        zombies.append({**s, 'monthly_drag': round(drag, 2)})

    if is_gem:
        uplift = (500 - monthly_units) * margin
        gems.append({**s, 'potential_uplift': round(uplift, 2)})

total_zombie_drag = sum(z['monthly_drag'] for z in zombies)
total_gem_uplift = sum(g['potential_uplift'] for g in gems)
combined = total_zombie_drag + total_gem_uplift

print(f"Zombie SKUs found: {len(zombies)}")
print(f"Hidden Gem SKUs found: {len(gems)}")
print(f"Total monthly zombie drag: Rs {total_zombie_drag:,.2f}")
print(f"Total hidden gem uplift: Rs {total_gem_uplift:,.2f}")
print(f"COMBINED VALUE: Rs {combined:,.2f}")

print("\nZombie SKU IDs:")
print([z['sku_id'] for z in zombies])

print("\nGem SKU IDs:")
print([g['sku_id'] for g in gems])

# Save outputs for the web app
output = {
    'total_skus': len(skus),
    'zombie_count': len(zombies),
    'gem_count': len(gems),
    'total_zombie_drag': round(total_zombie_drag, 2),
    'total_gem_uplift': round(total_gem_uplift, 2),
    'combined_value': round(combined, 2),
    'zombies': zombies,
    'gems': gems,
    'all_skus': skus,
}

with open('results.json', 'w') as f:
    json.dump(output, f, indent=2)

print("\nSaved results.json")
