import csv, os, math

DATA_DIR = os.path.dirname(os.path.abspath(__file__))
RATE = 83

# ─── 1. UPDATE EXISTING CSVs: price_usd → price_inr ───────────────────────

def convert_price_column(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, 'r', newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        rows = list(reader)
    header = rows[0]
    # find price_usd column
    idx = header.index('price_usd')
    header[idx] = 'price_inr'
    for row in rows[1:]:
        row[idx] = str(round(float(row[idx]) * RATE))
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(rows)
    print(f"  Updated {filename}: price_usd → price_inr ({len(rows)-1} rows)")

for fn in ['cpus.csv', 'gpus.csv', 'motherboards.csv', 'rams.csv', 'storages.csv', 'psus.csv', 'cases.csv']:
    convert_price_column(fn)

# ─── 1b. UPDATE build_templates.csv: price_usd→price_inr AND target_budget_usd→target_budget_inr ──
bt_path = os.path.join(DATA_DIR, 'build_templates.csv')
with open(bt_path, 'r', newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    bt_rows = list(reader)
header = bt_rows[0]
# rename target_budget_usd
bi = header.index('target_budget_usd')
header[bi] = 'target_budget_inr'
for row in bt_rows[1:]:
    row[bi] = str(round(float(row[bi]) * RATE))
# No price_usd column in build_templates — that's handled via the component CSVs
with open(bt_path, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerows(bt_rows)
print(f"  Updated build_templates.csv: target_budget_usd → target_budget_inr ({len(bt_rows)-1} rows)")

# ─── 2. CREATE NEW CSV FILES ──────────────────────────────────────────────

def amazon_link(name):
    return "https://www.amazon.in/s?k=" + name.replace(' ', '+')

def flipkart_link(name):
    return "https://www.flipkart.com/search?q=" + name.replace(' ', '+')

# ─── 2a. laptops.csv ─────────────────────────────────────────────────────
laptops_header = ['id','name','brand','processor','gpu','ram_gb','storage_gb','storage_type','display_size_inch','display_type','display_resolution','battery_wh','weight_kg','os','gaming_score','productivity_score','ml_score','price_inr','buy_link_amazon','buy_link_flipkart']
laptops_data = [
    ['lap_1','HP 15s-fq5330TU','HP','Intel Core i3-1215U','Intel UHD','8','512','NVMe SSD','15.6','IPS','1920x1080','41','1.69','Windows 11','15','55','10','38990'],
    ['lap_2','Acer Aspire 3 A315-44P','Acer','AMD Ryzen 5 5625U','AMD Radeon Graphics','8','512','NVMe SSD','15.6','IPS','1920x1080','50','1.78','Windows 11','20','60','15','37499'],
    ['lap_3','Lenovo IdeaPad Slim 3 15IAH8','Lenovo','Intel Core i5-12450H','Intel UHD','8','512','NVMe SSD','15.6','IPS','1920x1080','45','1.63','Windows 11','25','65','15','44990'],
    ['lap_4','Dell Inspiron 15 3520','Dell','Intel Core i5-1235U','Intel Iris Xe','8','512','NVMe SSD','15.6','IPS','1920x1080','54','1.65','Windows 11','20','65','15','46990'],
    ['lap_5','ASUS Vivobook 15 X1504ZA','ASUS','Intel Core i5-1235U','Intel Iris Xe','16','512','NVMe SSD','15.6','IPS','1920x1080','50','1.70','Windows 11','22','68','18','49990'],
    ['lap_6','HP Victus 15-fa1004TX','HP','Intel Core i5-12450H','NVIDIA GTX 1650 4GB','8','512','NVMe SSD','15.6','IPS','1920x1080','52.5','2.37','Windows 11','55','60','30','54990'],
    ['lap_7','Acer Nitro V ANV15-51','Acer','Intel Core i5-13420H','NVIDIA RTX 3050 6GB','8','512','NVMe SSD','15.6','IPS','1920x1080','57','2.10','Windows 11','62','62','40','59990'],
    ['lap_8','Lenovo IdeaPad Slim 5 14ABR8','Lenovo','AMD Ryzen 5 7530U','AMD Radeon Graphics','16','512','NVMe SSD','14.0','IPS','1920x1200','56.6','1.46','Windows 11','18','72','20','62990'],
    ['lap_9','Dell Inspiron 14 5430','Dell','Intel Core i5-1340P','Intel Iris Xe','16','512','NVMe SSD','14.0','IPS','1920x1200','54','1.48','Windows 11','20','73','22','64990'],
    ['lap_10','ASUS TUF Gaming F15 FX507ZC4','ASUS','Intel Core i5-12500H','NVIDIA RTX 3050 4GB','16','512','NVMe SSD','15.6','IPS','1920x1080','56','2.20','Windows 11','60','65','42','69990'],
    ['lap_11','MSI Thin GF63 12VE','MSI','Intel Core i5-12450H','NVIDIA RTX 4050 6GB','16','512','NVMe SSD','15.6','IPS','1920x1080','52.4','1.86','Windows 11','68','63','55','74990'],
    ['lap_12','Lenovo LOQ 15IRH8','Lenovo','Intel Core i5-13420H','NVIDIA RTX 4050 6GB','16','512','NVMe SSD','15.6','IPS','1920x1080','60','2.38','Windows 11','70','65','55','74999'],
    ['lap_13','HP Pavilion Plus 14-ey0047TU','HP','Intel Core Ultra 5 125H','Intel Arc Graphics','16','512','NVMe SSD','14.0','OLED','2880x1800','51','1.40','Windows 11','30','78','35','79990'],
    ['lap_14','ASUS ROG Strix G15 G513RM','ASUS','AMD Ryzen 7 6800H','NVIDIA RTX 3060 6GB','16','1000','NVMe SSD','15.6','IPS','1920x1080','90','2.30','Windows 11','75','72','60','89990'],
    ['lap_15','Dell G15 5530','Dell','Intel Core i7-13650HX','NVIDIA RTX 4060 8GB','16','1000','NVMe SSD','15.6','IPS','1920x1080','86','2.65','Windows 11','80','75','65','94990'],
    ['lap_16','Lenovo Legion 5 15IAH7H','Lenovo','Intel Core i7-12700H','NVIDIA RTX 4060 8GB','16','512','NVMe SSD','15.6','IPS','2560x1440','80','2.40','Windows 11','82','78','68','109990'],
    ['lap_17','ASUS ROG Strix G16 G614JV','ASUS','Intel Core i7-13650HX','NVIDIA RTX 4060 8GB','16','1000','NVMe SSD','16.0','IPS','2560x1600','90','2.50','Windows 11','82','78','68','119990'],
    ['lap_18','MSI Katana 15 B13VFK','MSI','Intel Core i7-13620H','NVIDIA RTX 4060 8GB','16','1000','NVMe SSD','15.6','IPS','1920x1080','85','2.25','Windows 11','80','75','65','99990'],
    ['lap_19','Apple MacBook Air M2','Apple','Apple M2','Apple M2 10-core GPU','8','256','NVMe SSD','13.6','IPS','2560x1664','52.6','1.24','macOS','30','80','55','99900'],
    ['lap_20','Apple MacBook Pro 14 M3 Pro','Apple','Apple M3 Pro','Apple M3 Pro 18-core GPU','18','512','NVMe SSD','14.2','IPS','3024x1964','72.4','1.61','macOS','50','92','80','169900'],
    ['lap_21','ASUS ROG Strix SCAR 16 G634JZ','ASUS','Intel Core i9-13980HX','NVIDIA RTX 4080 12GB','32','1000','NVMe SSD','16.0','IPS','2560x1600','240','2.50','Windows 11','95','90','88','219990'],
    ['lap_22','Lenovo ThinkPad X1 Carbon Gen 11','Lenovo','Intel Core i7-1365U','Intel Iris Xe','16','512','NVMe SSD','14.0','IPS','2560x1600','57','1.12','Windows 11','15','90','25','149990'],
    ['lap_23','HP ZBook Fury 16 G10','HP','Intel Core i9-13950HX','NVIDIA RTX 4000 Ada 12GB','32','1000','NVMe SSD','16.0','IPS','3840x2400','95','2.85','Windows 11','55','95','85','249990'],
    ['lap_24','MSI Raider GE78 HX 13VH','MSI','Intel Core i9-13950HX','NVIDIA RTX 4080 12GB','32','2000','NVMe SSD','17.0','IPS','2560x1600','99.99','2.80','Windows 11','96','92','90','239990'],
    ['lap_25','Dell XPS 15 9530','Dell','Intel Core i7-13700H','NVIDIA RTX 4060 8GB','16','512','NVMe SSD','15.6','OLED','3456x2160','86','1.86','Windows 11','72','88','62','159990'],
]
for row in laptops_data:
    name = row[1]
    row.append(amazon_link(name))
    row.append(flipkart_link(name))

with open(os.path.join(DATA_DIR, 'laptops.csv'), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(laptops_header)
    writer.writerows(laptops_data)
print(f"  Created laptops.csv ({len(laptops_data)} rows)")

# ─── 2b. monitors.csv ────────────────────────────────────────────────────
monitors_header = ['id','name','brand','size_inch','panel_type','resolution','refresh_rate_hz','response_time_ms','hdr_support','ports','price_inr','buy_link_amazon','buy_link_flipkart']
monitors_data = [
    ['mon_1','Acer Nitro VG240YS','Acer','24','IPS','1920x1080','165','0.5','No','HDMI 2.0 x2, DP 1.2','10999'],
    ['mon_2','LG 24GN60R-B UltraGear','LG','24','IPS','1920x1080','144','1','No','HDMI 1.4, DP 1.2','12499'],
    ['mon_3','Samsung Odyssey G3 LS27AG320','Samsung','27','VA','1920x1080','165','1','No','HDMI, DP, VGA','14999'],
    ['mon_4','BenQ GW2780','BenQ','27','IPS','1920x1080','60','5','No','HDMI, DP, VGA','14490'],
    ['mon_5','Dell S2722DGM','Dell','27','VA','2560x1440','165','1','HDR400','HDMI 2.0 x2, DP 1.2','19999'],
    ['mon_6','LG 27GP850-B UltraGear','LG','27','IPS','2560x1440','165','1','HDR400','HDMI 2.0, DP 1.4','26999'],
    ['mon_7','ASUS VG27AQ1A TUF Gaming','ASUS','27','IPS','2560x1440','170','1','HDR10','HDMI 2.0, DP 1.2','24999'],
    ['mon_8','MSI MAG 274QRF-QD','MSI','27','IPS','2560x1440','165','1','HDR400','HDMI 2.0b x2, DP 1.2a, USB-C','27999'],
    ['mon_9','Gigabyte M27Q X','Gigabyte','27','IPS','2560x1440','240','1','HDR400','HDMI 2.1 x2, DP 1.4, USB-C','32999'],
    ['mon_10','LG 27UL500-W','LG','27','IPS','3840x2160','60','5','HDR10','HDMI 2.0 x2, DP 1.4','22999'],
    ['mon_11','Dell U2723QE UltraSharp','Dell','27','IPS','3840x2160','60','5','HDR400','HDMI, DP 1.4, USB-C 90W','37999'],
    ['mon_12','Samsung Odyssey G7 LS32BG702','Samsung','32','IPS','3840x2160','144','1','HDR400','HDMI 2.1 x2, DP 1.4, USB-C','44999'],
    ['mon_13','LG 34WP65C-B UltraWide','LG','34','VA','3440x1440','160','1','HDR10','HDMI 2.0 x2, DP 1.4','34999'],
    ['mon_14','Dell S3423DWC','Dell','34','VA','3440x1440','100','4','HDR400','HDMI 2.0 x2, USB-C 65W','29999'],
    ['mon_15','ASUS ROG Swift PG27AQDM','ASUS','27','OLED','2560x1440','240','0.03','HDR10','HDMI 2.0, DP 1.4, USB-C','64999'],
    ['mon_16','MSI MPG 321URX QD-OLED','MSI','32','OLED','3840x2160','240','0.03','HDR True Black 400','HDMI 2.1 x2, DP 1.4, USB-C','79999'],
    ['mon_17','BenQ MOBIUZ EX2710U','BenQ','27','IPS','3840x2160','144','1','HDR600','HDMI 2.1 x2, DP 1.4, USB-C','52999'],
]
for row in monitors_data:
    name = row[1]
    row.append(amazon_link(name))
    row.append(flipkart_link(name))

with open(os.path.join(DATA_DIR, 'monitors.csv'), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(monitors_header)
    writer.writerows(monitors_data)
print(f"  Created monitors.csv ({len(monitors_data)} rows)")

# ─── 2c. keyboards.csv ──────────────────────────────────────────────────
keyboards_header = ['id','name','brand','type','switch_type','connectivity','layout','backlight','price_inr','buy_link_amazon','buy_link_flipkart']
keyboards_data = [
    ['kb_1','Cosmic Byte CB-GK-02','Cosmic Byte','Membrane','NA','Wired','Full','RGB','599'],
    ['kb_2','RedGear Shadow Blade','RedGear','Mechanical','Blue','Wired','Full','RGB','1499'],
    ['kb_3','Cosmic Byte CB-GK-18 Firefly','Cosmic Byte','Mechanical','Blue','Wired','Full','RGB','1799'],
    ['kb_4','Royal Kludge RK61','Royal Kludge','Mechanical','Brown','Both','60%','RGB','2799'],
    ['kb_5','HyperX Alloy Origins Core','HyperX','Mechanical','Red','Wired','TKL','RGB','5499'],
    ['kb_6','Logitech K380 Multi-Device','Logitech','Membrane','NA','Wireless','Full','None','2999'],
    ['kb_7','Logitech G213 Prodigy','Logitech','Membrane','NA','Wired','Full','RGB','3495'],
    ['kb_8','Corsair K55 RGB Pro','Corsair','Membrane','NA','Wired','Full','RGB','3299'],
    ['kb_9','Razer BlackWidow V3 Tenkeyless','Razer','Mechanical','Green','Wired','TKL','RGB','7999'],
    ['kb_10','Logitech G Pro X','Logitech','Mechanical','Blue','Wired','TKL','RGB','8999'],
    ['kb_11','Royal Kludge RK84','Royal Kludge','Mechanical','Brown','Both','75%','RGB','3999'],
    ['kb_12','Corsair K70 RGB Pro','Corsair','Mechanical','Red','Wired','Full','RGB','11499'],
    ['kb_13','Razer Huntsman V2 TKL','Razer','Mechanical','Red','Wired','TKL','RGB','12999'],
    ['kb_14','HyperX Alloy Elite 2','HyperX','Mechanical','Red','Wired','Full','RGB','7499'],
    ['kb_15','Logitech MX Keys S','Logitech','Membrane','NA','Wireless','Full','Single','9999'],
    ['kb_16','Razer DeathStalker V2 Pro','Razer','Mechanical','Red','Wireless','Full','RGB','14999'],
]
for row in keyboards_data:
    name = row[1]
    row.append(amazon_link(name))
    row.append(flipkart_link(name))

with open(os.path.join(DATA_DIR, 'keyboards.csv'), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(keyboards_header)
    writer.writerows(keyboards_data)
print(f"  Created keyboards.csv ({len(keyboards_data)} rows)")

# ─── 2d. mice.csv ───────────────────────────────────────────────────────
mice_header = ['id','name','brand','type','sensor_type','dpi_max','connectivity','weight_g','buttons','price_inr','buy_link_amazon','buy_link_flipkart']
mice_data = [
    ['mouse_1','Cosmic Byte Equinox Gamma','Cosmic Byte','Gaming','Optical','6400','Wired','80','6','349'],
    ['mouse_2','RedGear A-20','RedGear','Gaming','Optical','4800','Wired','90','6','499'],
    ['mouse_3','Logitech G102 Lightsync','Logitech','Gaming','Optical','8000','Wired','85','6','1295'],
    ['mouse_4','Logitech M240 Silent','Logitech','Office','Optical','4000','Wireless','76','3','1495'],
    ['mouse_5','Logitech G304 Lightspeed','Logitech','Gaming','Optical','12000','Wireless','99','6','2995'],
    ['mouse_6','HyperX Pulsefire Haste','HyperX','Gaming','Optical','16000','Wired','59','6','2999'],
    ['mouse_7','SteelSeries Rival 3','SteelSeries','Gaming','Optical','8500','Wired','77','6','2499'],
    ['mouse_8','Razer DeathAdder V3','Razer','Gaming','Optical','26000','Wired','59','5','4999'],
    ['mouse_9','Razer Viper Mini','Razer','Gaming','Optical','8500','Wired','61','6','2999'],
    ['mouse_10','Corsair M65 RGB Ultra','Corsair','Gaming','Optical','26000','Wired','97','8','4499'],
    ['mouse_11','Logitech MX Master 3S','Logitech','Ergonomic','Optical','8000','Wireless','141','7','8999'],
    ['mouse_12','Razer Basilisk V3','Razer','Gaming','Optical','26000','Wired','101','11','4999'],
    ['mouse_13','SteelSeries Aerox 3 Wireless','SteelSeries','Gaming','Optical','18000','Wireless','68','6','6499'],
    ['mouse_14','Corsair Dark Core RGB Pro SE','Corsair','Gaming','Optical','18000','Both','133','8','7499'],
    ['mouse_15','Logitech G Pro X Superlight 2','Logitech','Gaming','Optical','25600','Wireless','60','5','11999'],
    ['mouse_16','Razer Viper V3 Pro','Razer','Gaming','Optical','35000','Wireless','54','5','12499'],
]
for row in mice_data:
    name = row[1]
    row.append(amazon_link(name))
    row.append(flipkart_link(name))

with open(os.path.join(DATA_DIR, 'mice.csv'), 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(mice_header)
    writer.writerows(mice_data)
print(f"  Created mice.csv ({len(mice_data)} rows)")

# Clean up this script
print("\nAll 12 CSV files processed successfully!")
