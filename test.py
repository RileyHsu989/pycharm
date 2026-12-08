import csv

file_path = "Grocery_Inventory_and_Sales_Dataset.csv"

summary = {}
total_inv_all = 0.0
total_rev_all = 0.0
total_disc_all = 0.0
skipped_rows = 0

with open(file_path, mode="r", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = (row.get("Product_Name") or "").strip()
        raw_price = (row.get("Unit_Price") or "").replace("$", "").replace(",", "").strip()
        raw_stock = (row.get("Stock_Quantity") or "").strip()
        raw_sales = (row.get("Sales_Volume") or "").strip()

        # 若商品名稱或單價為空，先跳過避免 ValueError
        if not name or not raw_price:
            skipped_rows += 1
            continue

        try:
            price = float(raw_price)
            stock = int(float(raw_stock)) if raw_stock else 0
            sales = int(float(raw_sales)) if raw_sales else 0
        except ValueError:
            skipped_rows += 1
            continue

        inv_val = price * stock
        rev = price * sales
        disc_rev = rev * 0.9

        total_inv_all += inv_val
        total_rev_all += rev
        total_disc_all += disc_rev

        if name not in summary:
            summary[name] = {
                "stock_qty": 0,
                "inv_val": 0.0,
                "sales_vol": 0,
                "rev": 0.0,
                "disc_rev": 0.0,
            }
        summary[name]["stock_qty"] += stock
        summary[name]["inv_val"] += inv_val
        summary[name]["sales_vol"] += sales
        summary[name]["rev"] += rev
        summary[name]["disc_rev"] += disc_rev

print("=== 1. 每個商品的總庫存價值 ===")
for name, d in summary.items():
    print(f"{name}: ${d['inv_val']:.2f}")

best_seller = max(summary.items(), key=lambda item: item[1]["sales_vol"])
print("\n=== 2. 最暢銷商品 ===")
print(f"最暢銷商品：{best_seller[0]}（售出 {best_seller[1]['sales_vol']} 件，原收入 ${best_seller[1]['rev']:.2f}）")

print("\n=== 3. 9 折後收入 ===")
for name, d in summary.items():
    print(f"{name}: 9 折後收入 ${d['disc_rev']:.2f}")

print("\n=== 全檔總計 ===")
print(f"全檔總庫存價值：${total_inv_all:.2f}")
print(f"全檔原銷售收入：${total_rev_all:.2f}")
print(f"全檔 9 折後收入：${total_disc_all:.2f}")
if skipped_rows:
    print(f"（已跳過 {skipped_rows} 筆缺漏/異常資料列）")