from collections import defaultdict
from pathlib import Path

BASE_CANVAS_WIDTH = 2000
BASE_CANVAS_HEIGHT = 2300
SCALE = 1.35
CANVAS_WIDTH = int(BASE_CANVAS_WIDTH * SCALE)
CANVAS_HEIGHT = int(BASE_CANVAS_HEIGHT * SCALE)
FRAME_X = 50
FRAME_Y = 60
FRAME_WIDTH = 1880
FRAME_HEIGHT = 2100
BOX_WIDTH = 280
OUTCOME_WIDTH = 360
CAPABILITY_WIDTH = 360
VALUE_WIDTH = 460
BOX_HEIGHT = 120
CONSTRAINT_WIDTH = 360
CATEGORY_FONT_SIZE = 18
TITLE_FONT_SIZE = 22
FONT_FAMILY = "Segoe UI, Arial, sans-serif"
FILL_COLOR = "#F4E8A8"
STROKE_COLOR = "#D6C97E"
TEXT_COLOR = "#2E2E2E"
BACKGROUND_COLOR = "#3C4043"
BORDER_RADIUS = 4
STROKE_WIDTH = 1.2
ARROW_COLOR = "#DCC96F"
TITLE_COLOR = "#E6E6E6"
CONSTRAINT_ARROW_COLOR = "#E8DFA6"
CONSTRAINT_STROKE_WIDTH = 1.4


def node_config():
    stakeholder_positions = [260, 600, 1000, 1400, 1740]
    column_positions = [340, 820, 1180, 1660]
    y_stakeholder = 260
    y_driver = 640
    y_goal = 1020
    y_outcome = 1400
    y_capability = 1780
    y_value = 2120
    y_constraint_driver = 640
    y_constraint_outcome = 1400

    return [
        # Stakeholders
        ("stake_hospital", "Stakeholder", "Hospital", stakeholder_positions[0], y_stakeholder, BOX_WIDTH),
        ("stake_distribuidora", "Stakeholder", "Distribuidora", stakeholder_positions[1], y_stakeholder, BOX_WIDTH),
        ("stake_compras", "Stakeholder", "Setor de Compras", stakeholder_positions[2], y_stakeholder, BOX_WIDTH),
        ("stake_compliance", "Stakeholder", "Setor de Compliance", stakeholder_positions[3], y_stakeholder, BOX_WIDTH),
        ("stake_diretoria", "Stakeholder", "Diretoria Executiva", stakeholder_positions[4], y_stakeholder, BOX_WIDTH),
        # Drivers
        ("driver_rastreabilidade", "Driver", "Falta de Rastreabilidade dos Materiais OPME (Órteses, Próteses e Materiais Especiais)", column_positions[0], y_driver, BOX_WIDTH),
        ("driver_consignacoes", "Driver", "Dificuldade no Controle de Consignações", column_positions[1], y_driver, BOX_WIDTH),
        ("driver_custos", "Driver", "Altos Custos e Risco de Perdas Hospitalares", column_positions[2], y_driver, BOX_WIDTH),
        ("driver_compliance", "Driver", "Exigência de Compliance com Normas da ANVISA", column_positions[3], y_driver, BOX_WIDTH),
        # Goals
        ("goal_conformidade", "Goal", "Garantir Conformidade Regulatória", column_positions[0], y_goal, BOX_WIDTH),
        ("goal_eficiencia", "Goal", "Aumentar Eficiência Operacional", column_positions[1], y_goal, BOX_WIDTH),
        ("goal_perdas", "Goal", "Reduzir Perdas e Riscos Financeiros", column_positions[2], y_goal, BOX_WIDTH),
        ("goal_decisao", "Goal", "Melhorar a Tomada de Decisão com Dados", column_positions[3], y_goal, BOX_WIDTH),
        # Outcomes
        ("outcome_sistema", "Outcome", "Sistema Automatizado de Controle de Materiais OPME (Órteses, Próteses e Materiais Especiais)", column_positions[0], y_outcome, OUTCOME_WIDTH),
        ("outcome_reducao", "Outcome", "Redução de 30% nas Perdas Hospitalares", column_positions[1], y_outcome, OUTCOME_WIDTH),
        ("outcome_dashboards", "Outcome", "Dashboards e Relatórios de Compliance", column_positions[2], y_outcome, OUTCOME_WIDTH),
        ("outcome_rastreamento", "Outcome", "Rastreamento Completo de Lote, Série e Validade", column_positions[3], y_outcome, OUTCOME_WIDTH),
        # Capabilities
        ("cap_monitoramento", "Capability", "Monitoramento em Tempo Real de Estoque e Cirurgias", column_positions[0], y_capability, CAPABILITY_WIDTH),
        ("cap_consignacao", "Capability", "Controle Automatizado de Consignação", column_positions[1], y_capability, CAPABILITY_WIDTH),
        ("cap_gestao", "Capability", "Gestão de Validade, Lote e Rastreabilidade", column_positions[2], y_capability, CAPABILITY_WIDTH),
        ("cap_relatorios", "Capability", "Relatórios Preditivos e Indicadores de Performance", column_positions[3], y_capability, CAPABILITY_WIDTH),
        # Value
        ("value_final", "Value", "Confiabilidade, Eficiência e Redução de Riscos Operacionais", sum(column_positions) / len(column_positions), y_value, VALUE_WIDTH),
        # Constraints
        ("constraint_anvisa", "Constraint", "Regras e Padrões ANVISA (RDC 185/2001)", 120, y_constraint_driver, CONSTRAINT_WIDTH),
        ("constraint_erp", "Constraint", "Integração Obrigatória com ERP Hospitalar", 120, y_constraint_outcome, CONSTRAINT_WIDTH),
    ]


def edges_config():
    return [
        # Stakeholder -> Driver / Goal
        ("stake_hospital", "driver_rastreabilidade", "vertical"),
        ("stake_distribuidora", "driver_consignacoes", "vertical"),
        ("stake_compras", "driver_custos", "vertical"),
        ("stake_compliance", "driver_compliance", "vertical"),
        ("stake_diretoria", "goal_decisao", "diagonal"),
        # Driver -> Goal
        ("driver_rastreabilidade", "goal_conformidade", "vertical"),
        ("driver_consignacoes", "goal_eficiencia", "vertical"),
        ("driver_custos", "goal_perdas", "vertical"),
        ("driver_compliance", "goal_decisao", "vertical"),
        # Goal -> Outcome
        ("goal_conformidade", "outcome_sistema", "vertical"),
        ("goal_eficiencia", "outcome_reducao", "vertical"),
        ("goal_perdas", "outcome_dashboards", "vertical"),
        ("goal_decisao", "outcome_rastreamento", "vertical"),
        # Outcome -> Capability
        ("outcome_sistema", "cap_monitoramento", "vertical"),
        ("outcome_reducao", "cap_consignacao", "vertical"),
        ("outcome_dashboards", "cap_gestao", "vertical"),
        ("outcome_rastreamento", "cap_relatorios", "vertical"),
        # Capability -> Value
        ("cap_monitoramento", "value_final", "vertical"),
        ("cap_consignacao", "value_final", "vertical"),
        ("cap_gestao", "value_final", "vertical"),
        ("cap_relatorios", "value_final", "vertical"),
    ]


def constraint_edges():
    return [
        ("constraint_anvisa", "driver_rastreabilidade", "horizontal"),
        ("constraint_anvisa", "goal_conformidade", "horizontal"),
        ("constraint_anvisa", "outcome_sistema", "horizontal"),
        ("constraint_erp", "driver_custos", "horizontal"),
        ("constraint_erp", "outcome_dashboards", "horizontal"),
        ("constraint_erp", "cap_relatorios", "horizontal"),
    ]


def build_node(element_id, category, title, x, y, width):
    rect_x = x - width / 2
    rect_y = y - BOX_HEIGHT / 2
    lines = [
        f'<g id="{element_id}">',
        f'  <rect x="{rect_x}" y="{rect_y}" width="{width}" height="{BOX_HEIGHT}" rx="{BORDER_RADIUS}" ry="{BORDER_RADIUS}" fill="{FILL_COLOR}" stroke="{STROKE_COLOR}" stroke-width="{STROKE_WIDTH}" filter="url(#shadow)"/>',
        f'  <text x="{x}" y="{y - 25}" font-family="{FONT_FAMILY}" font-size="{CATEGORY_FONT_SIZE}" fill="{TEXT_COLOR}" text-anchor="middle">{category}</text>',
    ]
    split_lines = title.split("\n")
    total_lines = len(split_lines)
    line_spacing = 22
    block_height = (total_lines - 1) * line_spacing
    first_line_y = y - block_height / 2
    max_line_length = max(len(line) for line in split_lines)
    if max_line_length <= 40:
        font_size = TITLE_FONT_SIZE
    elif max_line_length <= 55:
        font_size = 20
    else:
        font_size = 18
    for idx, line in enumerate(split_lines):
        lines.append(
            f'  <text x="{x}" y="{first_line_y + idx * line_spacing}" font-family="{FONT_FAMILY}" font-size="{font_size}" fill="{TEXT_COLOR}" text-anchor="middle" dominant-baseline="middle">{line}</text>'
        )
    lines.append("</g>")
    return "\n".join(lines)


def orthogonal_path(start, end, orientation="vertical", offset=0):
    x1, y1 = start
    x2, y2 = end
    if orientation == "diagonal":
        return f"M {x1} {y1} L {x2} {y2}"
    if orientation == "vertical":
        bend_up = y1 + 40
        bend_down = y2 - 40
        if bend_down <= bend_up:
            bend_up = bend_down = (y1 + y2) / 2
        path_points = [(x1, y1)]
        if bend_up != y1:
            path_points.append((x1, bend_up))
        if offset:
            path_points.append((x1 + offset, bend_up))
            path_points.append((x1 + offset, bend_down))
            path_points.append((x2, bend_down))
        else:
            path_points.append((x1, bend_down))
            path_points.append((x2, bend_down))
        if (x2, y2) != path_points[-1]:
            path_points.append((x2, y2))
        d = [f"M {path_points[0][0]} {path_points[0][1]}"]
        for px, py in path_points[1:]:
            d.append(f"L {px} {py}")
        return " ".join(d)
    if orientation == "horizontal":
        path_points = [(x1, y1)]
        if offset:
            intermediate_y_start = y1 + offset
            intermediate_y_end = y2 + offset
            path_points.append((x1, intermediate_y_start))
            path_points.append((x2, intermediate_y_start))
            if intermediate_y_end != intermediate_y_start:
                path_points.append((x2, intermediate_y_end))
        else:
            mid_x = (x1 + x2) / 2
            path_points.append((mid_x, y1))
            path_points.append((mid_x, y2))
        if (x2, y2) != path_points[-1]:
            path_points.append((x2, y2))
        d = [f"M {path_points[0][0]} {path_points[0][1]}"]
        for px, py in path_points[1:]:
            d.append(f"L {px} {py}")
        return " ".join(d)
    raise ValueError("Unknown orientation")


def create_svg():
    nodes = node_config()
    node_lookup = {item[0]: item for item in nodes}

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CANVAS_WIDTH}" height="{CANVAS_HEIGHT}" viewBox="0 0 {CANVAS_WIDTH} {CANVAS_HEIGHT}" style="background:rgba(0,0,0,0);">',
        "  <defs>",
        '    <marker id="arrow" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto" markerUnits="strokeWidth">',
        f'      <path d="M0,0 L0,6 L9,3 z" fill="{ARROW_COLOR}"/>',
        "    </marker>",
        '    <filter id="shadow" x="-15%" y="-15%" width="140%" height="150%">',
        '      <feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.22"/>',
        "    </filter>",
        "  </defs>",
        f'  <rect x="0" y="0" width="{CANVAS_WIDTH}" height="{CANVAS_HEIGHT}" fill="{BACKGROUND_COLOR}" opacity="0.95"/>',
        f'  <g transform="scale({SCALE})">',
        f'    <rect x="{FRAME_X}" y="{FRAME_Y}" width="{FRAME_WIDTH}" height="{FRAME_HEIGHT}" rx="30" ry="30" fill="none" stroke="#ffd54f33" stroke-width="2"/>',
        f'    <text x="{BASE_CANVAS_WIDTH/2}" y="{FRAME_Y + 40}" font-family="{FONT_FAMILY}" font-size="36" font-weight="700" fill="{TITLE_COLOR}" text-anchor="middle">Sistema OPME – Visão da Arquitetura (TOGAF Fase A)</text>',
        f'    <text x="{BASE_CANVAS_WIDTH/2}" y="{FRAME_Y + 80}" font-family="{FONT_FAMILY}" font-size="17" fill="#DADADA" text-anchor="middle">Fase A – Architecture Vision | Framework TOGAF 10 | Linguagem ArchiMate</text>',
    ]

    for node in nodes:
        svg_parts.append("    " + build_node(*node).replace("\n", "\n    "))

    edges = edges_config()
    edge_groups = defaultdict(list)
    for idx, edge in enumerate(edges):
        source_id, _, orientation = edge
        if orientation == "vertical":
            edge_groups[source_id].append(idx)
    edge_offsets = {}
    for source_id, indices in edge_groups.items():
        count = len(indices)
        if count == 1:
            edge_offsets[indices[0]] = 0
            continue
        step = 50
        for pos, idx in enumerate(indices):
            edge_offsets[idx] = (pos - (count - 1) / 2) * step

    for idx, (source_id, target_id, orientation) in enumerate(edges):
        source = node_lookup[source_id]
        target = node_lookup[target_id]
        sx, sy = source[3], source[4] + BOX_HEIGHT / 2
        tx, ty = target[3], target[4] - BOX_HEIGHT / 2
        offset = edge_offsets.get(idx, 0) if orientation == "vertical" else 0
        path = orthogonal_path((sx, sy), (tx, ty), orientation, offset)
        svg_parts.append(
            f'    <path d="{path}" fill="none" stroke="{ARROW_COLOR}" stroke-width="1" marker-end="url(#arrow)"/>'
        )

    constraint_list = constraint_edges()
    constraint_groups = defaultdict(list)
    for idx, edge in enumerate(constraint_list):
        source_id, _, orientation = edge
        if orientation == "horizontal":
            constraint_groups[source_id].append(idx)
    constraint_offsets = {}
    for source_id, indices in constraint_groups.items():
        count = len(indices)
        if count == 1:
            constraint_offsets[indices[0]] = 0
            continue
        step = 60
        for pos, idx in enumerate(indices):
            constraint_offsets[idx] = (pos - (count - 1) / 2) * step

    for idx, (source_id, target_id, orientation) in enumerate(constraint_list):
        source = node_lookup[source_id]
        target = node_lookup[target_id]
        sx = source[3] + (source[5] / 2)
        sy = source[4]
        tx = target[3] - (target[5] / 2)
        ty = target[4]
        offset = constraint_offsets.get(idx, 0) if orientation == "horizontal" else 0
        path = orthogonal_path((sx, sy), (tx, ty), orientation, offset)
        svg_parts.append(
            f'    <path d="{path}" fill="none" stroke="{CONSTRAINT_ARROW_COLOR}" stroke-width="{CONSTRAINT_STROKE_WIDTH}" stroke-dasharray="4 8" marker-end="url(#arrow)"/>'
        )
    legend_y = FRAME_Y + FRAME_HEIGHT - 40
    footer_y = legend_y + 40
    svg_parts.extend(
        [
            f'    <text x="{BASE_CANVAS_WIDTH/2}" y="{legend_y}" font-family="{FONT_FAMILY}" font-size="15" fill="{TITLE_COLOR}" text-anchor="middle">Elementos utilizados: Stakeholder, Driver, Goal, Outcome, Capability, Value, Constraint</text>',
            f'    <text x="{BASE_CANVAS_WIDTH/2}" y="{footer_y}" font-family="{FONT_FAMILY}" font-size="12" fill="#C7C7C7" text-anchor="middle">Modelo desenvolvido por: Thomas Henrique Baute | FIAP – 2TDS | Ferramenta: Archi (ArchiMate 3.2)</text>',
        ]
    )
    svg_parts.append("  </g>")
    svg_parts.append("</svg>")
    return "\n".join(svg_parts)


def main():
    svg_content = create_svg()
    output_path = Path("diagrama_sistema_opme_architecture_vision.svg")
    output_path.write_text(svg_content, encoding="utf-8")
    print(f"Diagrama gerado em: {output_path.resolve()}")


if __name__ == "__main__":
    main()

