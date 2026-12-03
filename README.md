# nw_dw_683020251-7

นันทิกานต์ ดุเหว่า 6830202517

python -m venv .venv # create python env.
source .venv/bin/activate
pip install -r requirements.txt
python scripts/data_extract.py 
python scripts/qery.py "DESCRIBE raw_xxxx"  # ไม่ต้องมี sql ต่อท้าย
python scripts/query.py "SELECT table_name, table_type FROM information_schema.tables WHERE table_schema = 'main_staging' ORDER BY table_name" # เช็ค tables
python scripts/query.py "SELECT COUNT(*) AS row_count FROM main_warehouse.dim_shipper" # เช็คแถวของ dim นับ count
python scripts/query.py "SELECT * FROM main_warehouse.dim_shipper" # เหมือนกัน แค่โชว์เป็นแถว ไม่นับ count