from __future__ import annotations

from pathlib import Path

try:
    from src.validator import ValidationResult
except ImportError:
    from validator import ValidationResult

class ReportGenerator:


    def format_report(self, result: ValidationResult) -> str:
        if result.is_valid():
            status_text = "[APROVADO] - Arquivo em conformidade com o contrato."
        else:
            status_text = "[REPROVADO] - Inconsistências detectadas."

        lines: list[str] = [
            "RELATÓRIO DE VALIDAÇÃO DE QUALIDADE DE DADOS (v1.0)",
            f"Arquivo CSV   : {result.file_path}",
            f"Esquema JSON  : {result.schema_path}",
            f"Linhas lidas  : {result.total_rows}",
            f"Total de erros: {len(result.errors)}",
            f"Status Final  : {status_text}",
        ]

        if result.errors:
            lines.append("")
            lines.append("DETALHAMENTO DAS INCONSISTÊNCIAS:")
            for idx, err in enumerate(result.errors):
                lines.append(f"[Linha {err.row} | Coluna: {err.column}]")
                lines.append(f"  Valor encontrado : '{err.value}'")
                lines.append(f"  Regra violada    : {err.rule}")
                lines.append(f"  Motivo           : {err.message}")
                if idx < len(result.errors) - 1:
                    lines.append("")

        return "\n".join(lines)

    def print_report(self, result: ValidationResult) -> None:
        print(self.format_report(result))

    def export_txt(self, result: ValidationResult, output_path: str) -> None:
        destination = Path(output_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        content = self.format_report(result)
        destination.write_text(content + "\n", encoding="utf-8")
