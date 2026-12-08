# Gera en.html e es.html a partir do index.html (português), trocando os textos.
# Ao mudar um texto no index.html, ajuste a tradução aqui e rode: python traduzir.py
import pathlib, re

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
  '<h3>Questões comentadas</h3><p>ENADE, residência, concursos, vestibular e Teste de Progresso, com gabarito na hora e mais de 10 mil explicações.</p>':
    ('<h3>Questions with explanations</h3><p>National exams, residency, civil service and entrance exams, with instant answers and more than 10,000 explanations.</p>',
     '<h3>Preguntas comentadas</h3><p>Exámenes nacionales, residencia, oposiciones y exámenes de ingreso, con respuesta al instante y más de 10 mil explicaciones.</p>'),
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
  'Questões de residência, concursos, vestibular, Teste de Progresso e ENADE, além de questões autorais.':
    ('Questions from residency, civil service and university entrance exams, Progress Tests and ENADE (the Brazilian national exam), plus original questions.',
     'Preguntas de residencia, oposiciones, exámenes de ingreso, Test de Progreso y ENADE (examen nacional de Brasil), además de preguntas propias.'),
  '<span>Concursos</span>': ('<span>Civil service</span>', '<span>Oposiciones</span>'),
  '<span>Teste de Progresso</span>': ('<span>Progress Test</span>', '<span>Test de Progreso</span>'),
  '<span>Autorais</span>': ('<span>Original</span>', '<span>Propias</span>'),
  '14 dias grátis com acesso completo. Sem cartão.':
    ('14 days free with full access. No card required.',
     '14 días gratis con acceso completo. Sin tarjeta.'),
  '</b> questões para praticar':
    ('</b> questions to practice',
     '</b> preguntas para practicar'),
  '<span>Residência</span>':
    ('<span>Residency</span>',
     '<span>Residencia</span>'),
  '<span>Vestibular</span>':
    ('<span>Entrance exams</span>',
     '<span>Exámenes de ingreso</span>'),
  'aria-label="Áreas da odontologia"':
    ('aria-label="Areas of dentistry"',
     'aria-label="Áreas de la odontología"'),
  '<li>Saúde Coletiva</li><li>Estomatologia e Patologia Oral</li><li>Dentística</li><li>Anatomia e Escultura Dental</li><li>Cirurgia e Traumatologia</li><li>Endodontia</li><li>Farmacologia e Anestesiologia</li><li>Periodontia</li><li>Prótese</li><li>Odontopediatria</li><li>Ortodontia</li><li>Radiologia e Imaginologia</li><li>Oclusão e DTM</li>':
    ('<li>Public Health</li><li>Oral Medicine and Pathology</li><li>Restorative Dentistry</li><li>Dental Anatomy and Carving</li><li>Oral and Maxillofacial Surgery</li><li>Endodontics</li><li>Pharmacology and Anesthesiology</li><li>Periodontics</li><li>Prosthodontics</li><li>Pediatric Dentistry</li><li>Orthodontics</li><li>Radiology and Imaging</li><li>Occlusion and TMD</li>',
     '<li>Salud Colectiva</li><li>Estomatología y Patología Oral</li><li>Odontología Restauradora</li><li>Anatomía y Tallado Dental</li><li>Cirugía y Traumatología</li><li>Endodoncia</li><li>Farmacología y Anestesiología</li><li>Periodoncia</li><li>Prótesis</li><li>Odontopediatría</li><li>Ortodoncia</li><li>Radiología e Imagenología</li><li>Oclusión y TTM</li>'),
  'Desafio rápido':
    ('Quick challenge',
     'Desafío rápido'),
  'Será que você lembra?':
    ('Do you remember?',
     '¿Lo recuerdas?'),
  'Três perguntas, sem cadastro. Escolha uma alternativa e veja a explicação na hora.':
    ('Three questions, no sign-up. Pick an option and see the explanation right away.',
     'Tres preguntas, sin registro. Elige una alternativa y mira la explicación al instante.'),
  '<span>Anatomia dental</span>Quantas raízes tem, normalmente, o primeiro molar superior permanente?':
    ('<span>Dental anatomy</span>How many roots does a permanent maxillary first molar normally have?',
     '<span>Anatomía dental</span>¿Cuántas raíces tiene normalmente el primer molar superior permanente?'),
  '</i>Uma<':
    ('</i>One<',
     '</i>Una<'),
  '</i>Duas<':
    ('</i>Two<',
     '</i>Dos<'),
  '</i>Três<':
    ('</i>Three<',
     '</i>Tres<'),
  '<b>Resposta: C.</b> São três: duas vestibulares (mesial e distal) e uma palatina.':
    ('<b>Answer: C.</b> There are three: two buccal (mesial and distal) and one palatal.',
     '<b>Respuesta: C.</b> Son tres: dos vestibulares (mesial y distal) y una palatina.'),
  '<span>Anestesiologia</span>Qual nervo leva a sensibilidade à polpa dos molares inferiores?':
    ('<span>Anesthesiology</span>Which nerve supplies sensation to the pulp of the mandibular molars?',
     '<span>Anestesiología</span>¿Qué nervio da sensibilidad a la pulpa de los molares inferiores?'),
  '</i>Alveolar inferior<':
    ('</i>Inferior alveolar<',
     '</i>Alveolar inferior<'),
  '</i>Infraorbital<':
    ('</i>Infraorbital<',
     '</i>Infraorbitario<'),
  '<b>Resposta: B.</b> O alveolar inferior percorre o canal mandibular e inerva a polpa dos dentes inferiores.':
    ('<b>Answer: B.</b> The inferior alveolar nerve runs through the mandibular canal and supplies the pulp of the lower teeth.',
     '<b>Respuesta: B.</b> El alveolar inferior recorre el conducto mandibular e inerva la pulpa de los dientes inferiores.'),
  '<span>Cariologia</span>Abaixo de qual pH, aproximadamente, o esmalte começa a se desmineralizar?':
    ('<span>Cariology</span>Below approximately which pH does enamel start to demineralize?',
     '<span>Cariología</span>¿Por debajo de qué pH, aproximadamente, empieza a desmineralizarse el esmalte?'),
  '</i>5,5<':
    ('</i>5.5<',
     '</i>5,5<'),
  '</i>7,0<':
    ('</i>7.0<',
     '</i>7,0<'),
  '</i>8,5<':
    ('</i>8.5<',
     '</i>8,5<'),
  '<b>Resposta: A.</b> O pH crítico do esmalte é de cerca de 5,5. O da dentina é mais alto, perto de 6,5.':
    ('<b>Answer: A.</b> The critical pH of enamel is about 5.5. For dentin it is higher, close to 6.5.',
     '<b>Respuesta: A.</b> El pH crítico del esmalte es de alrededor de 5,5. El de la dentina es más alto, cerca de 6,5.'),
  '>Quero mais questões</a>':
    ('>I want more questions</a>',
     '>Quiero más preguntas</a>'),
  'Para quem é':
    ('Who it is for',
     'Para quién es'),
  'Em que fase você está?':
    ('Where are you in your journey?',
     '¿En qué etapa estás?'),
  'O mesmo app acompanha você do vestibular à carreira.':
    ('The same app goes with you from entrance exams to your career.',
     'La misma app te acompaña desde el examen de ingreso hasta la carrera profesional.'),
  '<h3>Quero entrar na faculdade</h3><p>Questões do ENEM e de vestibulares como a FUVEST para treinar antes da prova.</p>':
    ('<h3>I want to get into university</h3><p>Questions from ENEM and other Brazilian entrance exams, such as FUVEST, to practice before the test.</p>',
     '<h3>Quiero entrar en la universidad</h3><p>Preguntas del ENEM y de otros exámenes de ingreso de Brasil, como la FUVEST, para entrenar antes de la prueba.</p>'),
  '<h3>Estou na graduação</h3><p>Revise cada disciplina para as provas do semestre, o Teste de Progresso e o ENADE.</p>':
    ('<h3>I am in dental school</h3><p>Review each subject for your semester exams, the Progress Test and ENADE.</p>',
     '<h3>Estoy en la carrera</h3><p>Repasa cada asignatura para los exámenes del semestre, el Test de Progreso y el ENADE.</p>'),
  '<h3>Vou prestar residência</h3><p>Filtre por área, banca e ano e descubra onde ainda perde pontos.</p>':
    ('<h3>I am applying for residency</h3><p>Filter by subject, exam board and year and find out where you still lose points.</p>',
     '<h3>Voy a presentarme a la residencia</h3><p>Filtra por área, entidad examinadora y año y descubre dónde aún pierdes puntos.</p>'),
  '<h3>Quero passar em concurso</h3><p>Treine com questões de bancas como FCC, FGV e Instituto AOCP.</p>':
    ('<h3>I want a public service job</h3><p>Practice with questions from Brazilian exam boards such as FCC, FGV and Instituto AOCP.</p>',
     '<h3>Quiero aprobar una oposición</h3><p>Entrena con preguntas de entidades examinadoras de Brasil como FCC, FGV e Instituto AOCP.</p>'),
  '<span class="tag">Dúvidas</span>':
    ('<span class="tag">Questions</span>',
     '<span class="tag">Dudas</span>'),
  'Perguntas frequentes':
    ('Frequently asked questions',
     'Preguntas frecuentes'),
  '<summary>É grátis para começar?</summary><p>Sim. São 14 dias de acesso completo, sem informar cartão. Depois você pode assinar ou continuar na versão gratuita, com parte do conteúdo e 10 questões por dia, sem a Cúspide IA.</p>':
    ('<summary>Is it free to start?</summary><p>Yes. You get 14 days of full access, no card required. After that you can subscribe or stay on the free version, with part of the content and 10 questions a day, without Cúspide AI. Subscriptions are paid by credit card on the secure Stripe page and charged in Brazilian reais (BRL).</p>',
     '<summary>¿Es gratis para empezar?</summary><p>Sí. Son 14 días de acceso completo, sin tarjeta. Después puedes suscribirte o seguir en la versión gratuita, con parte del contenido y 10 preguntas al día, sin Cúspide IA. La suscripción se paga con tarjeta de crédito en la página segura de Stripe y se cobra en reales brasileños (BRL).</p>'),
  '<summary>Funciona no celular?</summary><p>Sim. O app abre no navegador do celular, do tablet ou do computador, e o seu progresso acompanha a sua conta.</p>':
    ('<summary>Does it work on my phone?</summary><p>Yes. The app opens in the browser on your phone, tablet or computer, and your progress follows your account.</p>',
     '<summary>¿Funciona en el móvil?</summary><p>Sí. La app se abre en el navegador del móvil, la tableta o el ordenador, y tu progreso acompaña a tu cuenta.</p>'),
  '<summary>De onde vêm as questões?</summary><p>De provas de residência, concursos, vestibulares, ENADE e Teste de Progresso, além de questões autorais. As de prova mostram a fonte, como banca e ano.</p>':
    ('<summary>Where do the questions come from?</summary><p>From residency, civil service and entrance exams, ENADE and the Progress Test, plus original questions. Exam questions show their source, such as exam board and year.</p>',
     '<summary>¿De dónde vienen las preguntas?</summary><p>De exámenes de residencia, oposiciones, exámenes de ingreso, ENADE y Test de Progreso, además de preguntas propias. Las de examen muestran la fuente, como la entidad examinadora y el año.</p>'),
  '<summary>Todas as questões têm explicação?</summary><p>Todas têm gabarito, e mais de 10 mil já têm explicação. Se ficar alguma dúvida, pergunte à Cúspide.</p>':
    ('<summary>Do all questions have an explanation?</summary><p>All of them have an answer key, and more than 10,000 already have an explanation. If you still have doubts, ask Cúspide.</p>',
     '<summary>¿Todas las preguntas tienen explicación?</summary><p>Todas tienen la respuesta correcta, y más de 10 mil ya tienen explicación. Si te queda alguna duda, pregúntale a Cúspide.</p>'),
  '<summary>Posso estudar em outro idioma?</summary><p>Sim. O app está em português, inglês e espanhol. O conteúdo que ainda não foi traduzido aparece em português.</p>':
    ('<summary>Can I study in another language?</summary><p>Yes. The app is available in Portuguese, English and Spanish. Content that has not been translated yet appears in Portuguese.</p>',
     '<summary>¿Puedo estudiar en otro idioma?</summary><p>Sí. La app está en portugués, inglés y español. El contenido que aún no se ha traducido aparece en portugués.</p>'),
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
  '<h3>Pratique</h3><p>Resolva questões e simulados e confira onde acertou e onde errou.</p>':
    ('<h3>Practice</h3><p>Solve questions and mock exams and see what you got right and wrong.</p>',
     '<h3>Practica</h3><p>Resuelve preguntas y simulacros y comprueba en qué acertaste y en qué fallaste.</p>'),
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
  'São 14 dias de acesso completo, sem informar cartão.':
    ('Get 14 days of full access, no card required.', 'Tienes 14 días de acceso completo, sin tarjeta.'),
  '>Criar minha conta</a>': ('>Create my account</a>', '>Crear mi cuenta</a>'),
  '>Privacidade</a>': ('>Privacy</a>', '>Privacidad</a>'),
  'Todos os direitos reservados.': ('All rights reserved.', 'Todos los derechos reservados.'),
}

for i, nome in enumerate(('en.html', 'es.html')):
    html = pt
    for k, v in T.items():
        assert html.count(k) == 1, f'texto não encontrado (ou repetido) no index.html: {k[:60]}'
        html = html.replace(k, v[i])
    if nome == 'en.html':  # milhar com vírgula em inglês
        html = re.sub(r'(<b data-n="\w+">)([\d.]+)', lambda m: m[1] + m[2].replace('.', ','), html)
    # Os links para o app (vários) abrem o app no idioma da página
    html = html.replace('app.odontomemory.com.br/?lang=pt', 'app.odontomemory.com.br/?lang=' + nome[:2])
    (pasta / nome).write_text(html, encoding='utf-8')
    print('gerado', nome)
