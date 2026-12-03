# Painel da loja Pro Gym (pré-visualização)

Baseado no template "Corbel" (Code and Chill), adaptado à Pro Gym: cores, MT, português, pedidos de suplementos e página de Stock com os dados reais de `../data/loja-alto-mae.json`.

    npm install
    npm run dev      # ver em desenvolvimento
    ./build.sh       # gera ../admin (PT) e ../en/admin (EN); traduções em tools/en.py

Sem login nem base de dados: o painel mostra só o stock real do Alto Maé; os pedidos começam vazios e as alterações ao stock ainda não ficam guardadas.
