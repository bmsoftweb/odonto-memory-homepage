// Atualiza os números de questões do index.html (<b data-n="...">) com o banco do app.
// Uso: node numeros.cjs && python traduzir.py   (conexão: ../code/.env)
const fs = require('fs'), path = require('path');
const code = path.join(__dirname, '../code');
process.loadEnvFile(path.join(code, '.env'));
const mysql = require(path.join(code, 'node_modules/mysql2/promise'));
const E = process.env, arq = path.join(__dirname, 'index.html');
(async () => {
  const c = await mysql.createConnection({ host: E.MYSQL_HOST, port: +(E.MYSQL_PORT || 3306), user: E.MYSQL_USER, password: E.MYSQL_PASSWORD, database: E.MYSQL_DATABASE });
  const [l] = await c.query("SELECT origem, COUNT(*) AS n FROM questoes WHERE ativo = 1 AND status = 'publicada' GROUP BY origem");
  await c.end();
  const n = Object.fromEntries(l.map(r => [r.origem, Number(r.n)]));
  n.autoral = (n.autoral || 0) + (n.professor || 0); delete n.professor; // "Autorais" inclui as dos professores
  n.total = Object.values(n).reduce((a, b) => a + b, 0);
  if (!n.total) throw new Error('nenhuma questão publicada: index.html não foi alterado');
  const html = fs.readFileSync(arq, 'utf8').replace(/(<b data-n="(\w+)">)[^<]*/g, (_, tag, k) => tag + String(n[k] || 0).replace(/\B(?=(\d{3})+$)/g, '.'));
  for (const k in n) if (!html.includes(`data-n="${k}"`)) console.warn('origem sem cartão no index.html:', k);
  fs.writeFileSync(arq, html);
  console.log(n);
})().catch(e => { console.error(e.message); process.exit(1); });
