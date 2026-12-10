# Histórico de versões

## 0.1.10 — 10/12/2026
- Teste grátis de 7 dias no lugar de 14, nas páginas em português, inglês e espanhol.

## 0.1.9 — 08/12/2026
- A questão do topo, a mesma do anúncio, agora pode ser respondida na própria página, com a explicação na hora.
- O "Desafio rápido" subiu para logo depois do topo.
- O botão "Começar agora" virou "Testar 14 dias grátis"; no celular, ele também acompanha a rolagem no rodapé da tela.

## 0.1.8 — 08/12/2026
- Páginas em inglês e espanhol: o aviso de que a assinatura só estava disponível no Brasil e com CPF deu lugar à forma de pagamento atual (cartão de crédito na página do Stripe, em reais).

## 0.1.7 — 08/12/2026
- Política de privacidade atualizada: a cobrança passou do Asaas para o Stripe, e o CPF não é mais guardado pelo ODONTOmemory em novas compras.

## 0.1.6 — 06/12/2026
- "Começar agora", "Quero mais questões" e "Criar minha conta" abrem direto a janela de cadastro do app.
- Os `utm_*` do anúncio passam da homepage para o app, para saber de qual anúncio veio cada cadastro (`medicao.js`).
- Pixel da Meta preparado, só com o aceite do visitante; fica desligado, sem aviso de cookies, até o número do Pixel ser preenchido em `medicao.js`.
- Nova página "Política de privacidade" (`privacidade.html`), com link no rodapé.

## 0.1.5 — 06/12/2026
- Número de questões atualizado para 30.072, com as 13 áreas da odontologia embaixo; novo script `numeros.cjs` atualiza os números direto do banco do app.
- Nova seção "Desafio rápido": três perguntas para responder na própria página, sem cadastro, com a explicação na hora.
- Novas seções "Para quem é" (vestibular, graduação, residência e concurso) e "Perguntas frequentes".
- Destaque para os 14 dias grátis com acesso completo, sem cartão, no topo e na chamada final.
- Texto corrigido: "gabarito na hora e mais de 10 mil explicações" no lugar de "comentário em cada alternativa".

## 0.1.4 — 05/12/2026
- Nova seção "Banco de questões" com o total de questões publicadas (5.724) e a divisão por origem: vestibular, residência, concursos, Teste de Progresso, ENADE e autorais, também em inglês e espanhol.
- Link do `style.css` com a versão (`?v=0.1.4`), para o navegador não usar o visual antigo guardado ao trocar de idioma.

## 0.1.3 — 05/12/2026
- Links para o app abrem no idioma da página: `?lang=pt`, `?lang=en` e `?lang=es` (o app guarda a escolha); `traduzir.py` já gera os links certos nas versões em inglês e espanhol.

## 0.1.2 — 05/12/2026
- Homepage também em inglês (`en.html`) e espanhol (`es.html`), com bandeirinhas no topo para escolher o idioma (a do idioma atual fica destacada).
- Visual movido para `style.css`, comum às três páginas; `traduzir.py` gera as versões em inglês e espanhol a partir do `index.html`.
- Topo compactado no celular para caber logo, bandeiras e Entrar.

## 0.1.1 — 04/12/2026
- Entrar, Começar agora, Criar minha conta e a logo levam para o app no novo endereço https://app.odontomemory.com.br (antes odonto-memory.bmsoft.com.br).

## 0.1.0 — 04/12/2026
- Primeira versão da homepage do ODONTOmemory, no modelo da homepage da MedSimple, com a mesma logo e as cores do app.
- Seções: topo com Entrar, apresentação com exemplo de questão, recursos, Cúspide IA, como funciona, criadores (Luis Carlos de Azevedo e Maria Cecília de Azevedo, com foto e currículo) e chamada final.
- Botões e logo levam para o app em https://odonto-memory.bmsoft.com.br.
