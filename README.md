# FBA price cliff calculator

> **Moved / 已迁移 (2026-12-24):** This tool is now maintained in the unified open-source tools monorepo:
> - Source: https://github.com/Martin075601/amazon-seller-tools/tree/main/fba-price-cliff
> - Live (EN): https://martin075601.github.io/amazon-seller-tools/fba-price-cliff/
> - 在线（中文）: https://martin075601.github.io/amazon-seller-tools/fba-price-cliff/zh.html
>
> The Pages URLs of this repository (`https://martin075601.github.io/fba-price-cliff/` and `/zh.html`) now redirect to the new location. This repository is archived and read-only.


From January 15, 2027, a US standard-size FBA item priced at $10.99 keeps less than the same item at $9.99, in all 21 weight tiers (15% referral fee).

- Calculator: https://martin075601.github.io/amazon-seller-tools/fba-price-cliff/
- 中文版: https://martin075601.github.io/amazon-seller-tools/fba-price-cliff/zh.html

One HTML file per language. No dependencies, no tracking, nothing leaves your browser.

## Check the math

```
python3 verify.py
```

## Scope

Non-apparel, non-dangerous standard-size items, off-peak rates, 3.5% surcharge included, each line rounded to the cent. Product cost, ads, storage, returns and any change in conversion are not included.

Fees: [Amazon's 2027 US fee announcement](https://sellingpartners.aboutamazon.com/update-to-us-referral-and-fulfillment-by-amazon-fees-for-2027). Tier rates were read from copies republished by [PPC Land](https://ppc.land/amazon-sellers-face-average-0-19-fba-fee-rise-from-january-15-2027/) and [GridWinner](https://www.gridwinner.com/tools/amazon-fba-fees). Seller Central is the final word.

MIT licensed.
