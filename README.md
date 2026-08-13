# MikroBot NOVA

Painel web + FastAPI para diagnóstico lógico e seguro de redes/sistemas.

## Recursos
- Interface responsiva para celular e PC.
- API sempre retorna JSON nas rotas `/api/*`.
- Diagnóstico local.
- Verificação de backend/frontend.
- Análise textual de configurações.
- Modo de baixo consumo: 1 worker.
- Sem alterações automáticas em roteadores.
- Funciona em GitHub Codespaces.

## Executar

```bash
bash start.sh
```

Depois abra a porta **8765** no Codespaces.

## Segurança
O NOVA não executa comandos de configuração de roteadores nem altera firewall, NAT ou credenciais automaticamente. Ele analisa e sugere verificações.
