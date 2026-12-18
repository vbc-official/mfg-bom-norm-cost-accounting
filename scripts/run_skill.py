#!/usr/bin/env python3
"""Python runner and input validator for mfg-bom-norm-cost-accounting."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "276",
  "slug": "mfg-bom-norm-cost-accounting",
  "title": "Xây dựng Định mức nguyên vật liệu (BOM) và tính giá thành sản xuất",
  "description": "Thiết lập cấu trúc định mức nguyên vật liệu đa cấp (Multi-level BOM), tỷ lệ hao hụt chuẩn và mô hình tính giá thành sản xuất theo lệnh hoặc theo công đoạn để kiểm soát biên lợi nhuận sản phẩm.",
  "category": "Sản xuất, Chất lượng, ISO & An toàn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Bản vẽ kỹ thuật và công thức sản phẩm",
      "detail": "Danh mục chi tiết linh kiện, nguyên liệu chính, phụ liệu, bao bì và bán thành phẩm cấu thành 1 đơn vị thành phẩm."
    },
    {
      "field": "Tỷ lệ hao hụt định mức",
      "detail": "Tỷ lệ phế liệu cắt gọt, bay hơi, thử máy hoặc hao hụt công đoạn được bộ phận Kỹ thuật và Sản xuất phê duyệt."
    },
    {
      "field": "Dữ liệu đơn giá vật tư và nhân công",
      "detail": "Giá nhập kho bình quân gia quyền hoặc FIFO của NVL, đơn giá nhân công trực tiếp theo giờ công hoặc sản phẩm."
    },
    {
      "field": "Chi phí sản xuất chung (Overhead)",
      "detail": "Khấu hao máy móc, điện nước xưởng, lương quản lý phân xưởng, bảo trì và tiêu thức phân bổ (giờ máy, giờ công, sản lượng)."
    },
    {
      "field": "Số liệu sản lượng và dở dang (WIP)",
      "detail": "Sản lượng nhập kho thành phẩm trong kỳ và mức độ hoàn thành của bán thành phẩm dở dang cuối kỳ."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân tách cấu trúc BOM đa cấp và mã hóa vật tư chuẩn",
      "actions": [
        "Xây dựng cây BOM từ cấp cao nhất (Thành phẩm - FG) xuống các cấp bán thành phẩm (SFG) và nguyên vật liệu thô (RM), bao bì đóng gói.",
        "Gán mã SKU duy nhất, đơn vị tính chuẩn (UOM) và hệ số quy đổi giữa đơn vị mua hàng và đơn vị xuất dùng sản xuất."
      ]
    },
    {
      "stepTitle": "Xác định định mức tiêu hao tinh (Net) và hao hụt (Gross)",
      "actions": [
        "Đo đạc hoặc tính toán lượng vật tư tinh nằm trên sản phẩm hoàn chỉnh (Net Quantity) dựa trên bản vẽ hoặc mẻ thử nghiệm.",
        "Cộng thêm tỷ lệ hao hụt công nghệ hợp lý theo từng công đoạn (Scrap %) để ra định mức cấp phát thực tế (Gross Quantity)."
      ]
    },
    {
      "stepTitle": "Thiết lập bảng giá thành tiêu chuẩn (Standard Costing)",
      "actions": [
        "Nhân định mức Gross với đơn giá vật tư chuẩn để ra chi phí NVL trực tiếp trên mỗi đơn vị sản phẩm.",
        "Cộng chi phí nhân công trực tiếp theo định mức giờ công và chi phí sản xuất chung phân bổ theo tiêu thức đã chọn."
      ]
    },
    {
      "stepTitle": "Tổng hợp chi phí thực tế và đánh giá sản phẩm dở dang",
      "actions": [
        "Tập hợp phiếu xuất kho thực tế, bảng chấm công phân xưởng và hóa đơn chi phí chung phát sinh trong kỳ vào từng lệnh sản xuất hoặc phân xưởng.",
        "Quy đổi sản phẩm dở dang cuối kỳ theo phương pháp sản lượng hoàn thành tương đương (Equivalent Units) để tính giá thành nhập kho thực tế."
      ]
    },
    {
      "stepTitle": "Phân tích biến động giá thành (Cost Variance Analysis)",
      "actions": [
        "Tách biệt chênh lệch do giá mua vật tư (Price Variance) và chênh lệch do tiêu hao vượt định mức tại xưởng (Usage/Yield Variance).",
        "Tổ chức rà soát định kỳ hàng tháng/quý giữa Kế toán, Kỹ thuật và Quản đốc để cập nhật phiên bản BOM mới khi có thay đổi thiết kế hoặc quy trình."
      ]
    }
  ],
  "rules": [
    "Định mức gộp (Gross BOM) = Định mức tinh (Net BOM) x (1 + Tỷ lệ hao hụt %). Hoặc Gross = Net / (1 - Tỷ lệ phế phẩm %).",
    "Giá thành đơn vị thực tế = (Chi phí dở dang đầu kỳ + Chi phí phát sinh trong kỳ - Chi phí dở dang cuối kỳ - Phế liệu thu hồi) / Sản lượng hoàn thành.",
    "Biến động tiêu hao NVL (Material Usage Variance) = (Lượng thực tế xuất dùng - Lượng định mức cho sản lượng thực tế) x Đơn giá chuẩn."
  ],
  "pitfalls": [
    "Dùng chung một bộ BOM thiết kế (EBOM) cho kế toán mà không bổ sung bao bì, vật tư phụ và hao hụt thực tế của BOM sản xuất (MBOM).",
    "Không tách biệt đơn vị tính khi mua (cuộn, thùng, kg) và khi xuất sản xuất (mét, cái, gram) dẫn đến sai lệch định mức gấp nhiều lần.",
    "Phân bổ chi phí sản xuất chung cào bằng theo sản lượng thay vì theo giờ chạy máy thực tế, làm méo mó giá thành sản phẩm phức tạp."
  ],
  "checklist": [
    "Bảng cấu trúc Multi-level BOM chuẩn có mã vật tư, đơn vị tính, định mức Net, tỷ lệ hao hụt và định mức Gross.",
    "Bảng tính Giá thành tiêu chuẩn (Standard Cost Sheet) và Giá thành thực tế theo từng mã sản phẩm/lệnh sản xuất.",
    "Báo cáo phân tích chênh lệch chi phí NVL, nhân công và sản xuất chung (Standard vs Actual Variance).",
    "Quy trình kiểm soát thay đổi kỹ thuật (ECN) và phê duyệt phiên bản BOM trước khi chạy lệnh sản xuất."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
