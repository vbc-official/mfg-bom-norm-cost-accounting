---
name: mfg-bom-norm-cost-accounting
description: >-
  Kích hoạt khi: Doanh nghiệp sản xuất cần chuẩn hóa định mức nguyên vật liệu, bán thành phẩm và bao bì cho sản phẩm mới hoặc sản phẩm hiện hữu. Thiết lập cấu trúc định mức nguyên vật liệu đa cấp (Multi-level BOM), tỷ lệ hao hụt chuẩn và mô hình tính giá thành sản xuất theo lệnh hoặc theo công đoạn để kiểm soát biên lợi nhuận sản phẩm. Đầu ra: Bảng cấu trúc Multi-level BOM chuẩn có mã vật tư, đơn vị tính, định mức Net, tỷ lệ hao hụt và định mức Gross.
---

# Xây dựng Định mức nguyên vật liệu (BOM) và tính giá thành sản xuất

> **Nhóm chuyên môn:** Sản xuất, Chất lượng, ISO & An toàn | **Repository:** `vbc-official/mfg-bom-norm-cost-accounting`

## 1. Khi nào kích hoạt
- Doanh nghiệp sản xuất cần chuẩn hóa định mức nguyên vật liệu, bán thành phẩm và bao bì cho sản phẩm mới hoặc sản phẩm hiện hữu.
- Kế toán giá thành và Kỹ thuật cần đối chiếu chênh lệch định mức (BOM Variance) giữa tiêu chuẩn thiết kế và thực tế xuất kho tại xưởng.
- Ban giám đốc cần tính giá thành kế hoạch (Standard Cost) và giá thành thực tế (Actual Cost) để ra quyết định báo giá gia công hoặc tối ưu giá bán.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Thông tư 200/2014/TT-BTC và Thông tư 133/2016/TT-BTC hướng dẫn hạch toán chi phí nguyên vật liệu trực tiếp (TK 621), nhân công trực tiếp (TK 622), sản xuất chung (TK 627) và tính giá thành (TK 154).
- Chuẩn mực Kế toán Việt Nam VAS 02 (Hàng tồn kho) về phương pháp tính giá gốc sản phẩm hoàn thành và đánh giá sản phẩm dở dang cuối kỳ.
- Thông lệ quản trị sản xuất APICS/ASCM về cấu trúc Bill of Materials (Engineering BOM vs Manufacturing BOM) và quản lý hao hụt (Scrap Factor).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Bản vẽ kỹ thuật và công thức sản phẩm** | Danh mục chi tiết linh kiện, nguyên liệu chính, phụ liệu, bao bì và bán thành phẩm cấu thành 1 đơn vị thành phẩm. |
| **Tỷ lệ hao hụt định mức** | Tỷ lệ phế liệu cắt gọt, bay hơi, thử máy hoặc hao hụt công đoạn được bộ phận Kỹ thuật và Sản xuất phê duyệt. |
| **Dữ liệu đơn giá vật tư và nhân công** | Giá nhập kho bình quân gia quyền hoặc FIFO của NVL, đơn giá nhân công trực tiếp theo giờ công hoặc sản phẩm. |
| **Chi phí sản xuất chung (Overhead)** | Khấu hao máy móc, điện nước xưởng, lương quản lý phân xưởng, bảo trì và tiêu thức phân bổ (giờ máy, giờ công, sản lượng). |
| **Số liệu sản lượng và dở dang (WIP)** | Sản lượng nhập kho thành phẩm trong kỳ và mức độ hoàn thành của bán thành phẩm dở dang cuối kỳ. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Phân tách cấu trúc BOM đa cấp và mã hóa vật tư chuẩn
  - Xây dựng cây BOM từ cấp cao nhất (Thành phẩm - FG) xuống các cấp bán thành phẩm (SFG) và nguyên vật liệu thô (RM), bao bì đóng gói.
  - Gán mã SKU duy nhất, đơn vị tính chuẩn (UOM) và hệ số quy đổi giữa đơn vị mua hàng và đơn vị xuất dùng sản xuất.

### Bước 2: Xác định định mức tiêu hao tinh (Net) và hao hụt (Gross)
  - Đo đạc hoặc tính toán lượng vật tư tinh nằm trên sản phẩm hoàn chỉnh (Net Quantity) dựa trên bản vẽ hoặc mẻ thử nghiệm.
  - Cộng thêm tỷ lệ hao hụt công nghệ hợp lý theo từng công đoạn (Scrap %) để ra định mức cấp phát thực tế (Gross Quantity).

### Bước 3: Thiết lập bảng giá thành tiêu chuẩn (Standard Costing)
  - Nhân định mức Gross với đơn giá vật tư chuẩn để ra chi phí NVL trực tiếp trên mỗi đơn vị sản phẩm.
  - Cộng chi phí nhân công trực tiếp theo định mức giờ công và chi phí sản xuất chung phân bổ theo tiêu thức đã chọn.

### Bước 4: Tổng hợp chi phí thực tế và đánh giá sản phẩm dở dang
  - Tập hợp phiếu xuất kho thực tế, bảng chấm công phân xưởng và hóa đơn chi phí chung phát sinh trong kỳ vào từng lệnh sản xuất hoặc phân xưởng.
  - Quy đổi sản phẩm dở dang cuối kỳ theo phương pháp sản lượng hoàn thành tương đương (Equivalent Units) để tính giá thành nhập kho thực tế.

### Bước 5: Phân tích biến động giá thành (Cost Variance Analysis)
  - Tách biệt chênh lệch do giá mua vật tư (Price Variance) và chênh lệch do tiêu hao vượt định mức tại xưởng (Usage/Yield Variance).
  - Tổ chức rà soát định kỳ hàng tháng/quý giữa Kế toán, Kỹ thuật và Quản đốc để cập nhật phiên bản BOM mới khi có thay đổi thiết kế hoặc quy trình.

## 5. Công thức & Quy tắc kiểm soát
- Định mức gộp (Gross BOM) = Định mức tinh (Net BOM) x (1 + Tỷ lệ hao hụt %). Hoặc Gross = Net / (1 - Tỷ lệ phế phẩm %).
- Giá thành đơn vị thực tế = (Chi phí dở dang đầu kỳ + Chi phí phát sinh trong kỳ - Chi phí dở dang cuối kỳ - Phế liệu thu hồi) / Sản lượng hoàn thành.
- Biến động tiêu hao NVL (Material Usage Variance) = (Lượng thực tế xuất dùng - Lượng định mức cho sản lượng thực tế) x Đơn giá chuẩn.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Dùng chung một bộ BOM thiết kế (EBOM) cho kế toán mà không bổ sung bao bì, vật tư phụ và hao hụt thực tế của BOM sản xuất (MBOM).
- [!] Không tách biệt đơn vị tính khi mua (cuộn, thùng, kg) và khi xuất sản xuất (mét, cái, gram) dẫn đến sai lệch định mức gấp nhiều lần.
- [!] Phân bổ chi phí sản xuất chung cào bằng theo sản lượng thay vì theo giờ chạy máy thực tế, làm méo mó giá thành sản phẩm phức tạp.

### Checklist đầu ra bắt buộc
- [ ] Bảng cấu trúc Multi-level BOM chuẩn có mã vật tư, đơn vị tính, định mức Net, tỷ lệ hao hụt và định mức Gross.
- [ ] Bảng tính Giá thành tiêu chuẩn (Standard Cost Sheet) và Giá thành thực tế theo từng mã sản phẩm/lệnh sản xuất.
- [ ] Báo cáo phân tích chênh lệch chi phí NVL, nhân công và sản xuất chung (Standard vs Actual Variance).
- [ ] Quy trình kiểm soát thay đổi kỹ thuật (ECN) và phê duyệt phiên bản BOM trước khi chạy lệnh sản xuất.
