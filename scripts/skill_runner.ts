import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
