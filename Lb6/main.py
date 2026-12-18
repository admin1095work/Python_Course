from typing import Protocol, Any
import csv
import io
import json

class ReportExporter(Protocol):
    def export(self, rows: list[dict[str, Any]]) -> str:
        pass

class CSVExporter:
    def export(self, rows: list[dict[str, Any]]) -> str:
        if not rows:
            return ""
        headers = list(dict.fromkeys(key for row in rows for key in row))
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=headers, restval="")
        writer.writeheader()
        writer.writerows(rows)
        return buffer.getvalue().strip()

class JsonExporter:
    def export(self, rows: list[dict[str, Any]]) -> str:
        return json.dumps(rows, ensure_ascii=False, indent=2)

class MarkdownTableExporter:
    def export(self, rows: list[dict[str, Any]]) -> str:
        if not rows:
            return ""
        headers = list(dict.fromkeys(key for row in rows for key in row))
        header_line = "| " + " | ".join(headers) + " |"
        separator_line = "| " + " | ".join("---" for _ in headers) + " |"
        data_lines = [
            "| " + " | ".join(str(row.get(col, "")) for col in headers) + " |"
            for row in rows
        ]
        return "\n".join([header_line, separator_line, *data_lines])

def build_report(rows: list[dict[str, Any]], exporter: ReportExporter) -> str:
    return exporter.export(rows)

if __name__ == '__main__':
    sales_data = [
        {"day": "Mon", "orders": 12, "revenue": 24000},
        {"day": "Tue", "orders": 18, "revenue": 31500},
    ]

    for exporter in (JsonExporter(), CSVExporter(), MarkdownTableExporter()):
        print()
        print(f"=== {exporter.__class__.__name__} ===")
        print(build_report(sales_data, exporter))
        print()