# Gera en.html e es.html a partir do index.html (português), trocando os textos.
# Ao mudar um texto no index.html, ajuste a tradução aqui e rode: python traduzir.py
import pathlib

pasta = pathlib.Path(__file__).parent
pt = (pasta / 'index.html').read_text(encoding='utf-8')

T = {  # texto em português: (inglês, espanhol)
  '<html lang="pt-BR">': ('<html lang="en">', '<html lang="es">'),
  'aria-current="page"><svg role="img" aria-label="Português">': ('><svg role="img" aria-label="Português">', '><svg role="img" aria-label="Português">'),
  'hreflang="en"><svg': ('hreflang="en" aria-current="page"><svg', 'hreflang="en"><svg'),
  'hreflang="es"><svg': ('hreflang="es"><svg', 'hreflang="es" aria-current="page"><svg'),
  '<title>ODONTOmemory — estudos de odontologia</title>': ('<title>ODONTOmemory — dentistry studies</title>', '<title>ODONTOmemory — estudios de odontología</title>'),
  'Questões comentadas, flashcards com repetição espaçada, simulados, resumos e a Cúspide, tutora com IA. A plataforma de estudos de odontologia da BMsoft.':
    ('Questions with explanations, spaced-repetition flashcards, mock exams, summaries and Cúspide, an AI tutor. The dentistry study platform by BMsoft.',
     'Preguntas comentadas, flashcards con repetición espaciada, simulacros, resúmenes y Cúspide, tutora con IA. La plataforma de estudios de odontología de BMsoft.'),
  '>Recursos</a>': ('>Features</a>', '>Recursos</a>'),
  '>Criadores</a>': ('>Creators</a>', '>Creadores</a>'),
  '>Entrar</a>': ('>Sign in</a>', '>Entrar</a>'),
  '<span class="tag">Estudos de odontologia</span>': ('<span class="tag">Dentistry studies</span>', '<span class="tag">Estudios de odontología</span>'),
  'Aprenda de verdade.<br><span>Lembre na hora da prova.</span>': ('Really learn it.<br><span>Remember it on exam day.</span>', 'Aprende de verdad.<br><span>Recuerda en el examen.</span>'),
  'Questões comentadas, flashcards com repetição espaçada, simulados, resumos e a Cúspide, tutora com IA. Tudo num lugar só, do primeiro período à residência.':
    ('Questions with explanations, spaced-repetition flashcards, mock exams, summaries and Cúspide, an AI tutor. All in one place, from your first semester to residency.',
     'Preguntas comentadas, flashcards con repetición espaciada, simulacros, resúmenes y Cúspide, tutora con IA. Todo en un solo lugar, del primer semestre a la residencia.'),
  '>Começar agora</a>': ('>Get started</a>', '>Empezar ahora</a>'),
  '>Conheça os recursos</a>': ('>See the features</a>', '>Conoce los recursos</a>'),
  'aria-label="Exemplo de questão no app"': ('aria-label="Sample question in the app"', 'aria-label="Ejemplo de pregunta en la app"'),
  '<span class="on">Questões</span><span>Flashcards</span><span>Simulados</span><span>Resumos</span>':
    ('<span class="on">Questions</span><span>Flashcards</span><span>Mock exams</span><span>Summaries</span>',
     '<span class="on">Preguntas</span><span>Flashcards</span><span>Simulacros</span><span>Resúmenes</span>'),
  'Questão 03/20': ('Question 03/20', 'Pregunta 03/20'),
  '<span>Endodontia</span><span>Diagnóstico pulpar</span>': ('<span>Endodontics</span><span>Pulp diagnosis</span>', '<span>Endodoncia</span><span>Diagnóstico pulpar</span>'),
  'Paciente relata dor espontânea, intensa e prolongada no dente 36, que piora ao deitar e persiste após o estímulo térmico. O diagnóstico mais provável é:':
    ('A patient reports spontaneous, intense and lingering pain in tooth 36 that gets worse when lying down and persists after thermal stimulus. The most likely diagnosis is:',
     'El paciente relata dolor espontáneo, intenso y prolongado en el diente 36, que empeora al acostarse y persiste tras el estímulo térmico. El diagnóstico más probable es:'),
  '</i>Pulpite reversível<': ('</i>Reversible pulpitis<', '</i>Pulpitis reversible<'),
  '</i>Pulpite irreversível sintomática<': ('</i>Symptomatic irreversible pulpitis<', '</i>Pulpitis irreversible sintomática<'),
  '</i>Necrose pulpar<': ('</i>Pulp necrosis<', '</i>Necrosis pulpar<'),
  '</i>Periodontite apical crônica<': ('</i>Chronic apical periodontitis<', '</i>Periodontitis apical crónica<'),
  '<span class="tag">Recursos</span>': ('<span class="tag">Features</span>', '<span class="tag">Recursos</span>'),
  'Tudo o que você precisa para estudar odontologia': ('Everything you need to study dentistry', 'Todo lo que necesitas para estudiar odontología'),
  'Pratique, revise no momento certo e acompanhe a sua evolução.': ('Practice, review at the right time and track your progress.', 'Practica, repasa en el momento justo y sigue tu evolución.'),
  '<h3>Questões comentadas</h3><p>ENADE, residência, concursos, vestibular e Teste de Progresso, com comentário em cada alternativa.</p>':
    ('<h3>Questions with explanations</h3><p>National exams, residency, civil service and entrance exams, with an explanation for every option.</p>',
     '<h3>Preguntas comentadas</h3><p>Exámenes nacionales, residencia, oposiciones y exámenes de ingreso, con comentario en cada alternativa.</p>'),
  'Repetição espaçada (SM-2): cada cartão volta exatamente quando você está prestes a esquecer.':
    ('Spaced repetition (SM-2): each card comes back right when you are about to forget it.',
     'Repetición espaciada (SM-2): cada tarjeta vuelve justo cuando estás a punto de olvidarla.'),
  '<h3>Simulados</h3><p>Monte provas por área e tempo e treine como no dia do exame.</p>':
    ('<h3>Mock exams</h3><p>Build exams by subject and time limit and practice as if it were exam day.</p>',
     '<h3>Simulacros</h3><p>Arma exámenes por área y tiempo y entrena como el día de la prueba.</p>'),
  '<h3>Resumos</h3><p>Conteúdo direto ao ponto para revisar antes da prova.</p>':
    ('<h3>Summaries</h3><p>Straight-to-the-point content to review before the exam.</p>',
     '<h3>Resúmenes</h3><p>Contenido directo al grano para repasar antes del examen.</p>'),
  '<h3>Pílulas</h3><p>Conceitos curtos para estudar em poucos minutos, em qualquer lugar.</p>':
    ('<h3>Pills</h3><p>Short concepts to study in a few minutes, anywhere.</p>',
     '<h3>Píldoras</h3><p>Conceptos cortos para estudiar en pocos minutos, en cualquier lugar.</p>'),
  '<h3>Desempenho</h3><p>Acertos por área e assunto para saber exatamente onde focar.</p>':
    ('<h3>Performance</h3><p>Scores by subject and topic so you know exactly where to focus.</p>',
     '<h3>Desempeño</h3><p>Aciertos por área y tema para saber exactamente dónde enfocarte.</p>'),
  '<h3>Cronograma</h3><p>Plano de estudos organizado até a data da sua prova.</p>':
    ('<h3>Study plan</h3><p>An organized schedule all the way to your exam date.</p>',
     '<h3>Cronograma</h3><p>Plan de estudios organizado hasta la fecha de tu examen.</p>'),
  'Tutora com inteligência artificial que tira dúvidas a qualquer hora.':
    ('An artificial intelligence tutor that answers your questions at any time.', 'Tutora con inteligencia artificial que resuelve dudas a cualquier hora.'),
  '<span class="tag">Banco de questões</span>': ('<span class="tag">Question bank</span>', '<span class="tag">Banco de preguntas</span>'),
  '<b>5.724</b> questões para praticar': ('<b>5,724</b> questions to practice', '<b>5.724</b> preguntas para practicar'),
  'Questões de residência, vestibular, concursos, Teste de Progresso e ENADE, além de questões autorais.':
    ('Questions from residency, university entrance and civil service exams, Progress Tests and ENADE (the Brazilian national exam), plus original questions.',
     'Preguntas de residencia, exámenes de ingreso, oposiciones, Test de Progreso y ENADE (examen nacional de Brasil), además de preguntas propias.'),
  '<b>2.502</b><span>Vestibular</span>': ('<b>2,502</b><span>Entrance exams</span>', '<b>2.502</b><span>Exámenes de ingreso</span>'),
  '<b>2.444</b><span>Residência</span>': ('<b>2,444</b><span>Residency</span>', '<b>2.444</b><span>Residencia</span>'),
  '<span>Concursos</span>': ('<span>Civil service</span>', '<span>Oposiciones</span>'),
  '<span>Teste de Progresso</span>': ('<span>Progress Test</span>', '<span>Test de Progreso</span>'),
  '<span>Autorais</span>': ('<span>Original</span>', '<span>Propias</span>'),
  'Uma tutora de odontologia sempre disponível': ('A dentistry tutor that is always available', 'Una tutora de odontología siempre disponible'),
  'Pergunte sobre qualquer assunto, peça explicações de uma questão ou um resumo rápido. A Cúspide responde na hora, no seu ritmo.':
    ('Ask about any topic, request an explanation of a question or a quick summary. Cúspide answers instantly, at your pace.',
     'Pregunta sobre cualquier tema, pide la explicación de una pregunta o un resumen rápido. Cúspide responde al instante, a tu ritmo.'),
  'aria-label="Exemplo de conversa com a Cúspide"': ('aria-label="Sample conversation with Cúspide"', 'aria-label="Ejemplo de conversación con Cúspide"'),
  'Qual a diferença entre pulpite reversível e irreversível?': ('What is the difference between reversible and irreversible pulpitis?', '¿Cuál es la diferencia entre pulpitis reversible e irreversible?'),
  'Na reversível a dor é provocada e some logo após o estímulo. Na irreversível ela é espontânea, intensa e persiste depois do estímulo, muitas vezes piorando à noite.':
    ('In reversible pulpitis the pain is provoked and fades right after the stimulus. In irreversible pulpitis it is spontaneous, intense and lingers after the stimulus, often getting worse at night.',
     'En la reversible el dolor es provocado y desaparece poco después del estímulo. En la irreversible es espontáneo, intenso y persiste tras el estímulo, a menudo empeorando de noche.'),
  'E a conduta em cada caso?': ('And how should each case be treated?', '¿Y la conducta en cada caso?'),
  '<span class="tag">Como funciona</span>': ('<span class="tag">How it works</span>', '<span class="tag">Cómo funciona</span>'),
  'Estude com método': ('Study with a method', 'Estudia con método'),
  '<h3>Pratique</h3><p>Resolva questões e simulados e leia os comentários de cada alternativa.</p>':
    ('<h3>Practice</h3><p>Solve questions and mock exams and read the explanation for each option.</p>',
     '<h3>Practica</h3><p>Resuelve preguntas y simulacros y lee los comentarios de cada alternativa.</p>'),
  '<h3>Revise</h3><p>Os flashcards trazem de volta o que você está prestes a esquecer.</p>':
    ('<h3>Review</h3><p>Flashcards bring back what you are about to forget.</p>',
     '<h3>Repasa</h3><p>Los flashcards traen de vuelta lo que estás a punto de olvidar.</p>'),
  '<h3>Acompanhe</h3><p>Veja o seu desempenho por área e ajuste o cronograma.</p>':
    ('<h3>Track</h3><p>See your performance by subject and adjust your study plan.</p>',
     '<h3>Sigue</h3><p>Mira tu desempeño por área y ajusta el cronograma.</p>'),
  '<span class="tag">Criadores</span>': ('<span class="tag">Creators</span>', '<span class="tag">Creadores</span>'),
  'Quem criou o ODONTOmemory': ('Who created ODONTOmemory', 'Quién creó ODONTOmemory'),
  'alt="Foto de Luis': ('alt="Photo of Luis', 'alt="Foto de Luis'),
  'alt="Foto de Maria': ('alt="Photo of Maria', 'alt="Foto de Maria'),
  'CEO da BMsoft Sistemas': ('CEO of BMsoft Sistemas', 'CEO de BMsoft Sistemas'),
  'Empreendedor em tecnologia da informação há 30 anos. Graduado em Sistemas de Informação pela FURB e em Administração de Empresas pela UNIDAVI, onde também fez pós-graduação em Desenvolvimento Web.':
    ('Information technology entrepreneur for 30 years. Bachelor\'s degrees in Information Systems from FURB and in Business Administration from UNIDAVI, where he also completed a postgraduate degree in Web Development.',
     'Emprendedor en tecnología de la información desde hace 30 años. Graduado en Sistemas de Información por la FURB y en Administración de Empresas por la UNIDAVI, donde también hizo un posgrado en Desarrollo Web.'),
  'Cirurgiã-dentista e professora universitária': ('Dentist and university professor', 'Cirujana dentista y profesora universitaria'),
  'Mestre e especialista pela USP, com mais de 10 anos de experiência. Especialista em Odontologia Estética e Reabilitação, fundou a clínica Casa do Sorriso, em Lontras (SC). Produz conteúdo educativo de odontologia para mais de 130 mil seguidores no Instagram (':
    ('Master\'s degree and specialization from USP, with over 10 years of experience. A specialist in Aesthetic Dentistry and Oral Rehabilitation, she founded the Casa do Sorriso clinic in Lontras, Santa Catarina, Brazil. She creates educational dentistry content for more than 130,000 followers on Instagram (',
     'Máster y especialista por la USP, con más de 10 años de experiencia. Especialista en Odontología Estética y Rehabilitación, fundó la clínica Casa do Sorriso, en Lontras (Santa Catarina, Brasil). Produce contenido educativo de odontología para más de 130 mil seguidores en Instagram ('),
  ') e participa de ações sociais pelo Brasil.': (') and takes part in volunteer health projects across Brazil.', ') y participa en acciones sociales por todo Brasil.'),
  'Comece a estudar hoje': ('Start studying today', 'Empieza a estudiar hoy'),
  'Crie sua conta e tenha questões, flashcards e a Cúspide na palma da mão.':
    ('Create your account and have questions, flashcards and Cúspide in the palm of your hand.', 'Crea tu cuenta y ten preguntas, flashcards y Cúspide en la palma de tu mano.'),
  '>Criar minha conta</a>': ('>Create my account</a>', '>Crear mi cuenta</a>'),
  'Todos os direitos reservados.': ('All rights reserved.', 'Todos los derechos reservados.'),
}

for i, nome in enumerate(('en.html', 'es.html')):
    html = pt
    for k, v in T.items():
        assert html.count(k) == 1, f'texto não encontrado (ou repetido) no index.html: {k[:60]}'
        html = html.replace(k, v[i])
    # Os links para o app (vários) abrem o app no idioma da página
    html = html.replace('app.odontomemory.com.br/?lang=pt', 'app.odontomemory.com.br/?lang=' + nome[:2])
    (pasta / nome).write_text(html, encoding='utf-8')
    print('gerado', nome)
