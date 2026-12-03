#!/usr/bin/env python3
"""Gera src/generated/corbel.en.tsx (versão inglesa do painel) a partir do ficheiro português.
Usado por build.sh antes do build EN. Acrescentar aqui qualquer texto novo do painel."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "src", "components", "ui", "corbel-sales-dashboard.tsx")
OUT = os.path.join(HERE, "..", "src", "generated", "corbel.en.tsx")

# Exact source fragments (applied first, longest first)
RAW = {
 'const fmt = (n: number) => Math.round(n).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g, ".");': 'const fmt = (n: number) => Math.round(n).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g, ",");',
 'const moneyK = (n: number) => `${(n / 1000).toFixed(1).replace(".", ",")} mil MT`;': 'const moneyK = (n: number) => `${(n / 1000).toFixed(1)}k MT`;',
 'const pct = (n: number, d = 0) => `${(n * 100).toFixed(d).replace(".", ",")}%`;': 'const pct = (n: number, d = 0) => `${(n * 100).toFixed(d)}%`;',
 'if (min < 60) return `há ${Math.round(min)} min`;': 'if (min < 60) return `${Math.round(min)} min ago`;',
 'if (min < 1440) return `há ${Math.round(min / 60)} h`;': 'if (min < 1440) return `${Math.round(min / 60)} h ago`;',
 'return d === 1 ? "ontem" : `há ${d} dias`;': 'return d === 1 ? "yesterday" : `${d} days ago`;',
 'if (min < 1) return "agora";': 'if (min < 1) return "just now";',
 'const MONTHS = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"];': 'const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];',
 'const DAYS = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"];': 'const DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];',
 'const DAYPARTS = ["Madrugada", "Manhã", "Tarde", "Noite"];': 'const DAYPARTS = ["Early hours", "Morning", "Afternoon", "Evening"];',
 'const DAYPART_SHORT = ["Madr.", "Manhã", "Tarde", "Noite"];': 'const DAYPART_SHORT = ["Early", "Morn.", "Aft.", "Eve."];',
 'text: `${p.name}: só ${p.qty} ${p.qty === 1 ? "unidade" : "unidades"}`': 'text: `${p.name}: only ${p.qty} ${p.qty === 1 ? "unit" : "units"}`',
 '{avail.length} de {known.length} produtos têm unidades. {out.length} estão esgotados e {low.length} estão nas últimas unidades.': '{avail.length} of {known.length} products have units. {out.length} are out of stock and {low.length} are on their last units.',
 '{p.qty} {p.qty === 1 ? "unidade" : "unidades"}': '{p.qty} {p.qty === 1 ? "unit" : "units"}',
 '{c.units} un. · {c.avail}/{c.n} disp.': '{c.units} units · {c.avail}/{c.n} avail.',
 '{money(value)} no total': '{money(value)} in total',
 '{p.price ? money(p.price) : "sem preço"}': '{p.price ? money(p.price) : "no price"}',
 '{year === "cur" ? "este ano" : `em ${YEAR - 1}`}': '{year === "cur" ? "this year" : `in ${YEAR - 1}`}',
 '">média {moneyK': '">avg {moneyK',
 '{money(v * 1000)} faturação{isFc(shown) ? " (previsão)" : ""}': '{money(v * 1000)} revenue{isFc(shown) ? " (forecast)" : ""}',
 '{isFc(i) ? " previsão" : ""}': '{isFc(i) ? " forecast" : ""}',
 'Stock Alto Maé{on ? " · nova" : ""}': 'Alto Maé stock{on ? " · new" : ""}',
 'ROLES[[2, 2, 2, 2][i] ?? 4] ?? "Só ver"': 'ROLES[[2, 2, 2, 2][i] ?? 4] ?? "View only"',
 'role: "Dono", hue: 24': 'role: "Owner", hue: 24',
 'useState({ email: "", role: "Receção" })': 'useState({ email: "", role: "Reception" })',
 'setInvite({ email: "", role: "Receção" })': 'setInvite({ email: "", role: "Reception" })',
 'const SWITCH_HREF = "../en/admin/";': 'const SWITCH_HREF = "../../admin/";',
 'const SWITCH_LABEL = "EN";': 'const SWITCH_LABEL = "PT";',
 'const SWITCH_TITLE = "Ver em inglês";': 'const SWITCH_TITLE = "Ver em português";',
 '{p.price === null ? <span className="cb-faint font-medium">sob consulta</span>': '{p.price === null ? <span className="cb-faint font-medium">on request</span>',
 '{draftPrice === "" ? "Sob consulta" : draftQty === 0 ? "Esgotado" : draftQty <= 3 ? "Últimas unidades" : "Em stock"}': '{draftPrice === "" ? "Price on request" : draftQty === 0 ? "Out of stock" : draftQty <= 3 ? "Last units" : "In stock"}',
 '{num(h[hot.r]?.[hot.c] ?? 0)} pedidos</b>': '{num(h[hot.r]?.[hot.c] ?? 0)} orders</b>',
}

# Whole texts: replaced when they stand as a "string", `template`, >jsx text< or a JSX text line
TXT = {
 "Tudo": "All", "WhatsApp e site": "WhatsApp and website", "Balcão": "Counter",
 "Vendas ao balcão": "Counter sales", "Pedidos à distância": "Remote orders", "Pedidos por canal": "Orders by channel", "Site (loja)": "Website (shop)",
 "Acima do objetivo": "Above target", "Os dois canais venderam mais do que no mês passado. O WhatsApp puxou mais.": "Both channels sold more than last month. WhatsApp led.",
 "O WhatsApp está a crescer": "WhatsApp is growing", "Mais pedidos desde que a loja passou a estar no site.": "More orders since the shop went on the website.",
 "Balcão um pouco abaixo": "Counter slightly behind", "Menos vendas nos dias de semana. Ao fim de semana continua forte.": "Fewer weekday sales. Weekends are still strong.",
 "Novo": "New", "Pago": "Paid", "Separado": "Picked", "Pronto a levantar": "Ready for pickup", "Levantado": "Collected",
 "Receção Alto Maé": "Reception Alto Maé", "Receção Matola": "Reception Matola", "Receção Marés": "Reception Marés", "Receção Zimpeto": "Reception Zimpeto",
 "Pagamento": "Payment", "Comprado ao balcão": "Bought at the counter", "Levantar na receção, ${city}": "Pick up at reception, ${city}",
 "Proteínas": "Proteins", "Ganho de massa": "Mass gainers", "Creatina": "Creatine", "Aminoácidos": "Amino acids", "Pré-treino": "Pre-workout",
 "Queima de gordura": "Fat burners", "Vitaminas e suporte": "Vitamins and support",
 "vs mês passado": "vs last month", "em 100 pontos": "of 100 points",
 "Faturação": "Revenue", "Faturação da loja por mês. Valores de exemplo.": "Shop revenue per month. Sample values.",
 "Faturação mensal, ${yr}. Usa as setas para ler cada mês.": "Monthly revenue, ${yr}. Use the arrow keys to read each month.",
 "Previsão": "Forecast", "Pedidos": "Orders", "vs ano passado": "vs last year", "Ano": "Year",
 "Pedidos por altura do dia": "Orders by time of day", "Quando chegam os pedidos, nas últimas 4 semanas. Valores de exemplo.": "When orders arrive, last 4 weeks. Sample values.",
 "Mais movimento: ${DAYS[busiest.c]}, ${DAYPARTS[busiest.r]}, com ${num(busiest.v)} pedidos.": "Busiest: ${DAYS[busiest.c]}, ${DAYPARTS[busiest.r]}, with ${num(busiest.v)} orders.",
 "${num(h[hot.r]?.[hot.c] ?? 0)} pedidos": "${num(h[hot.r]?.[hot.c] ?? 0)} orders",
 "Pedidos deste mês e de onde vieram. Valores de exemplo.": "Orders this month and where they came from. Sample values.",
 "${v.label} por origem": "${v.label} by source",
 # stock dashboard
 "Pro Gym Alto Maé, resumo do stock": "Pro Gym Alto Maé, stock summary", "Indicador": "Measure", "Valor": "Value",
 "Valor do stock (MT)": "Stock value (MT)", "Unidades": "Units", "Produtos": "Products", "Disponíveis": "Available",
 "Últimas unidades": "Last units", "Esgotados": "Out of stock", "Sem preço ou quantidade": "No price or quantity", "Categoria": "Category",
 "Valor (MT)": "Value (MT)", "Resumo do stock exportado": "Stock summary exported",
 "Valor do stock": "Stock value", "Quantidade × preço de cada produto com preço.": "Quantity × price of each priced product.",
 "${num(units)} unidades": "${num(units)} units", "Ver stock": "See stock",
 "Produtos disponíveis": "Products available", "Produtos com 1 ou mais unidades.": "Products with 1 or more units.",
 "de ${items.length} na lista": "of ${items.length} listed",
 "Produtos com 3 unidades ou menos.": "Products with 3 units or fewer.", "para encomendar": "to reorder", "Ver quais": "See which",
 "Produtos com 0 unidades.": "Products with 0 units.", "+ ${ask.length} sem preço ou quantidade": "+ ${ask.length} without price or quantity",
 "Folha de contagem de stock, Pro Gym Alto Maé": "Stock count sheet, Pro Gym Alto Maé",
 "Abrir stock": "Open stock", "Exportar": "Export", "Números principais": "Key figures",
 "Disponibilidade": "Availability", "Parte dos produtos contados que tem pelo menos 1 unidade.": "Share of counted products with at least 1 unit.",
 "% dos produtos disponíveis": "% of products available",
 "Stock em boa forma": "Stock in good shape", "Metade da lista por repor": "Half the list needs restocking", "Muitos produtos em falta": "Many products missing",
 "Ver o que falta": "See what's missing", "Valor por categoria": "Value by category",
 "Valor do stock por categoria": "Stock value by category", "Quantidade × preço, somado por categoria.": "Quantity × price, added up per category.",
 "Para encomendar": "To reorder", "Produtos com mais valor parado": "Products with most value on the shelf",
 "Mais valor em stock": "Most value in stock", "Os produtos onde está mais dinheiro parado em prateleira.": "The products holding the most money on the shelf.",
 # orders
 "Todos": "All", "Novos": "New", "Pagos": "Paid", "Separados": "Picked", "Prontos": "Ready", "Levantados": "Collected",
 "Pedidos em aberto": "Open orders", "${money(open.reduce((s, o) => s + orderTotal(o), 0))} por levantar": "${money(open.reduce((s, o) => s + orderTotal(o), 0))} to collect",
 "Prontos a levantar": "Ready for pickup", "À espera na receção": "Waiting at reception",
 "Vendas, últimos 7 dias": "Sales, last 7 days", "${week.length} pedidos": "${week.length} orders",
 "Pedido médio": "Average order", "WhatsApp e balcão": "WhatsApp and counter",
 "Números dos pedidos": "Order figures", "Estado do pedido": "Order status", "Canal": "Channel",
 "Todos os canais": "All channels", "Procurar pedidos": "Search orders", "Pedido, cliente ou ginásio": "Order, customer or gym",
 "Pedido": "Order", "Cliente": "Customer", "Quando": "Placed", "Itens": "Items", "Estado": "Status",
 "Pedido ${o.id}, ${o.customer}, ${STATUS_LABEL[o.status]}": "Order ${o.id}, ${o.customer}, ${STATUS_LABEL[o.status]}",
 "Nenhum pedido aqui": "No orders here", "Ainda não há pedidos registados": "No orders recorded yet",
 "Escolhe outro estado ou limpa a pesquisa.": "Pick another status or clear the search.",
 "Hoje os pedidos da loja chegam pelo WhatsApp. Quando o painel tiver base de dados, cada pedido feito no site fica aqui, com o estado até ser levantado.": "Today shop orders arrive by WhatsApp. Once the dashboard has a database, every order placed on the website shows up here, with its status until it is collected.",
 "Detalhes": "Details", "Fechar": "Close", "Pedido ${o.id}": "Order ${o.id}",
 "Marcar como": "Mark as", "Concluir": "Done", "Feito": "Placed", "Estado: ${STATUS_LABEL[o.status]}": "Status: ${STATUS_LABEL[o.status]}",
 "Subtotal": "Subtotal", "Entrega": "Delivery", "Levantamento no ginásio": "Pickup at the gym",
 "Levantamento e pagamento": "Pickup and payment", "Levantamento": "Pickup", "Por pagar": "Not paid yet",
 "Atividade": "Activity", "Pedido feito": "Order placed", "Marcado como ${STATUS_LABEL[h.status].toLowerCase()}": "Marked as ${STATUS_LABEL[h.status].toLowerCase()}",
 "Pedido ${id}: ${label}": "Order ${id}: ${label}",
 # settings
 "Perfil": "Profile", "Loja": "Shop", "Notificações": "Notifications", "Equipa": "Team",
 "Pedidos novos": "New orders", "Um aviso por cada pedido, pelo WhatsApp ou ao balcão.": "One alert per order, by WhatsApp or at the counter.",
 "Stock baixo": "Low stock", "Quando um produto fica com 3 unidades ou menos.": "When a product drops to 3 units or fewer.",
 "Mensagens de clientes": "Customer messages", "Mensagens novas no WhatsApp e no Instagram.": "New WhatsApp and Instagram messages.",
 "Relatório semanal": "Weekly report", "Vendas e produtos mais vendidos, todas as segundas às 8h.": "Sales and best sellers, every Monday at 8 AM.",
 "Novidades do painel": "Dashboard news", "Funções novas, cerca de uma vez por mês.": "New features, about once a month.",
 "Moçambique, Maputo (CAT)": "Mozambique, Maputo (CAT)", "África do Sul, Joanesburgo": "South Africa, Johannesburg",
 "Administração": "Management", "Gerente": "Manager", "Receção": "Reception", "Staff da loja": "Shop staff", "Só ver": "View only",
 "Escreve um email como nome@progym.co.mz": "Enter an email like name@progym.co.mz", "A loja precisa de um nome": "The shop needs a name",
 "Verifica o campo assinalado": "Check the highlighted field", "Definições guardadas": "Settings saved", "Alterações descartadas": "Changes discarded",
 "Essa pessoa já está na equipa": "That person is already on the team", "O limite é de ${SEATS} contas": "The limit is ${SEATS} accounts",
 "Convite enviado para ${v}": "Invite sent to ${v}", "Secções das definições": "Settings sections",
 "O teu perfil": "Your profile", "Como apareces para a equipa e nas notas dos pedidos.": "How you appear to the team and on order notes.",
 "Dono · {saved.store}": "Owner · {saved.store}", "Nome completo": "Full name", "Função": "Role", "Só outro dono pode mudar isto.": "Only another owner can change this.",
 "Dono": "Owner", "Aparência": "Appearance", "Muda logo, neste aparelho.": "Applies straight away, on this device.",
 "Tema": "Theme", "O escuro cansa menos a vista à noite.": "Dark is easier on the eyes at night.", "Claro": "Light", "Escuro": "Dark",
 "Cores": "Colours", "Laranja Pro Gym por defeito. As cores dos estados mantêm o significado em todas as paletas.": "Pro Gym orange by default. Status colours keep their meaning in every palette.",
 "Dados da loja": "Shop details", "Aparecem nos recibos e na barra de cima.": "Shown on receipts and in the top bar.",
 "Nome da loja": "Shop name", "Moeda": "Currency", "Dólar americano (USD)": "US dollar (USD)", "Fuso horário": "Time zone",
 "Ginásios com loja": "Gyms with a shop", "Onde os clientes levantam os pedidos.": "Where customers collect their orders.",
 "Morada": "Address", "Cidade e código postal": "City and postcode", "Horário da loja": "Shop hours", "Ex.: o horário do ginásio": "E.g. the gym's opening hours",
 "Enviar-me um email sobre": "Email me about", "Vai para o email do teu perfil.": "Sent to the email on your profile.",
 "${mates.length} de ${SEATS} contas usadas · ${pending} por aceitar": "${mates.length} of ${SEATS} accounts used · ${pending} pending",
 "${mates.length} de ${SEATS} contas usadas": "${mates.length} of ${SEATS} accounts used",
 "Convidar por email": "Invite by email", "nome@progym.co.mz": "name@progym.co.mz", "Convidar": "Invite", "Tu": "You",
 "Convite por aceitar": "Invite pending", "Função de {m.name}": "Role for {m.name}",
 "Cancelar convite de ${m.email}": "Cancel invite for ${m.email}", "Remover ${m.name}": "Remove ${m.name}",
 "Convite cancelado": "Invite cancelled", "${m.name} removido": "${m.name} removed",
 "Alterações por guardar": "Unsaved changes", "Tens alterações por guardar": "You have unsaved changes", "Descartar": "Discard", "Guardar": "Save",
 # nav / shell
 "Painel": "Dashboard", "Stock": "Stock", "Definições": "Settings", "Páginas": "Pages", "Mais páginas": "More pages",
 "Mudar para tema claro": "Switch to light theme", "Mudar para tema escuro": "Switch to dark theme",
 "Ferramentas": "Tools", "Pedidos, ${openOrders} em aberto": "Orders, ${openOrders} open", "Marcar como lidas": "Mark all read",
 "Mais": "More", "${storeName}: painel": "${storeName}: dashboard", "Pro Gym · Loja": "Pro Gym · Shop",
 "Suplementos · Alto Maé": "Supplements · Alto Maé", "Principal": "Main", "Equipa: 5 pessoas": "Team: 5 people",
 "Entrou como {me.name}": "Signed in as {me.name}", "Nesta secção": "In this section",
 "Os números vêm da folha de contagem de stock do Pro Gym Alto Maé": "Figures come from the Pro Gym Alto Maé stock count sheet",
 "Stock do Alto Maé": "Alto Maé stock",
 # stock page
 "Em stock": "In stock", "Esgotado": "Out of stock", "Sem dados": "No data", "Últimas": "Last units",
 "${num(units)} unidades na loja": "${num(units)} units in the shop",
 "${(counts.in ?? 0) + (counts.low ?? 0)} disponíveis": "${(counts.in ?? 0) + (counts.low ?? 0)} available",
 "3 ou menos: encomendar": "3 or fewer: reorder", "${counts.ask ?? 0} sem preço ou quantidade": "${counts.ask ?? 0} without price or quantity",
 "Stock atualizado (ainda não fica guardado)": "Stock updated (not saved yet)",
 "Produto": "Product", "Preço (MT)": "Price (MT)", "Quantidade": "Quantity", "Exportados ${shown.length} produtos": "Exported ${shown.length} products",
 "Números do stock": "Stock figures", "Estado do stock": "Stock status", "Procurar produto": "Search products", "Todas": "All",
 "Preço": "Price", "Nenhum produto aqui": "No products here", "Escolhe outra categoria ou limpa a pesquisa.": "Pick another category or clear the search.",
 "Stock da contagem do Pro Gym Alto Maé. Por agora as alterações feitas aqui não ficam guardadas: quando o painel tiver login e base de dados, cada mudança fica registada e a loja do site atualiza sozinha.": "Stock from the Pro Gym Alto Maé count. For now, changes made here are not saved: once the dashboard has a login and a database, every change is recorded and the website shop updates on its own.",
 "Cancelar": "Cancel", "Quantidade em stock": "Quantity in stock", "Menos um": "One less", "Mais um": "One more",
 "Deixa vazio para mostrar «preço sob consulta» na loja.": "Leave empty to show “price on request” in the shop.",
 "Resumo": "Summary", "Valor em stock": "Value in stock", "Na loja do site": "In the website shop",
 "progym-stock-alto-mae.csv": "progym-stock-alto-mae.csv",
}

def main():
    s = open(SRC, encoding="utf-8").read()
    for a in sorted(RAW, key=len, reverse=True):
        if a not in s: print("RAW not found:", a[:70], file=sys.stderr)
        s = s.replace(a, RAW[a])
    for a in sorted(TXT, key=len, reverse=True):
        b = TXT[a]; ea = re.escape(a)
        s = re.sub(r'(["`])' + ea + r'(["`])', lambda m: m.group(1) + b + m.group(2), s)
        s = re.sub(r'>(\s*)' + ea + r'(\s*)<', lambda m: ">" + m.group(1) + b + m.group(2) + "<", s)
        s = re.sub(r'>' + ea + r' <', ">" + b.replace("\\", "\\\\") + " <", s)       # "Title <InfoDot"
        s = re.sub(r'>' + ea + r' (\{)', lambda m: ">" + b + " {", s)                # "Marcar como {x}"
        s = re.sub(r'\}' + ea + r'<', lambda m: "}" + b + "<", s)                    # icon}Text<
        s = re.sub(r'(\n\s+)' + ea + r'(\n)', lambda m: m.group(1) + b + m.group(2), s)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    main()
