# -*- coding: utf-8 -*-
"""Conteúdo em português de The Love Theory. Fonte de verdade do site PT.
A estrutura do pensamento está em STRUCTURE.md (EN, fonte) e ESTRUTURA.md (PT)."""

LANG = "pt-BR"
SITE_NAME = "The Love Theory"
TAGLINE = "Olhe para quem você mantém por perto. É você que está ali."
DESCRIPTION = ("Um mapa de como amamos: amigos, parceiros, família, ídolos, animais e nós mesmos. "
               "Dezoito propriedades, uma escala para medir o que você sente por alguém hoje, "
               "um teste de casal, um teste de amor-próprio e um mapa de quem você é no amor.")

NAV = [
    ("index.html", "Início"),
    ("teoria.html", "Teoria"),
    ("escala.html", "Love Scale"),
    ("casal.html", "Teste de Casal"),
    ("amor-proprio.html", "Self Love"),
    ("autodescoberta.html", "Self Discover"),
    ("ficar.html", "Ficar ou ir?"),
    ("retratos.html", "Meus retratos"),
]

TOOLS = [
    dict(slug="teoria.html", name="The Love Theory", kicker="A teoria",
         text="O conteúdo: o que forma um amor, de onde cada parte vem, o que o tempo faz, os tipos de amor e de atração, os atalhos que usamos."),
    dict(slug="escala.html", name="Love Scale", kicker="Escala do amor",
         text="O que eu sinto por esta pessoa, hoje. A mesma régua para amizade, romance, família e fã. Com vários retratos, a constelação mostra o que se repete."),
    dict(slug="casal.html", name="Teste de Casal", kicker="Couple Test",
         text="O que cada um sente, acha que o outro sente, combinou e supõe ter combinado. E onde essas quatro camadas não batem."),
    dict(slug="amor-proprio.html", name="Self Love", kicker="Amor-próprio",
         text="A mesma régua apontada para mim. Sem confundir amor-próprio com narcisismo."),
    dict(slug="autodescoberta.html", name="Self Discover", kicker="Autodescoberta",
         text="Quem eu sou como pessoa que ama e deseja, em réguas deslizantes, com a posição que a sociedade presume marcada em cada uma."),
    dict(slug="ficar.html", name="Ficar ou ir?", kicker="Stay or Go",
         text="Devo ficar com essa pessoa? Linhas vermelhas fora da balança; prós e contras com os pesos que você ajusta; as razões para ficar, de amor ou de prisão."),
]

# ---------------------------------------------------------------------------
# As 18 propriedades
# ---------------------------------------------------------------------------
GROUPS = [
    ("puxam", "Famílias que puxam"),
    ("aquecem", "Famílias que aquecem"),
    ("sustentam", "Famílias que sustentam"),
    ("apertam", "Famílias que apertam"),
    ("tempo", "Famílias que medem o tempo e o retorno"),
    ("pesa", "A família que pesa"),
]

# Cada propriedade: slug, nome, en, grupo, lead, subs, nota, roots (raízes para o valor alto/baixo),
# expr (agressiva / pacífica), selflove (pergunta em 1ª pessoa), quick (1 item), deep (3 itens),
# root_q (pergunta discriminadora de raiz com opções -> rótulo da raiz), reverse (True = valor alto é sombra)
PROPS = [
    dict(slug="atracao", name="Atração", en="Attraction", group="puxam",
         lead="O que me puxa para a pessoa.",
         subs=["Física, padrão de beleza", "Charme, carisma, presença", "Sexual, desejo", "Fetiche e preferências específicas",
               "Intelectual (a cabeça dela me atrai)", "Química (voz, cheiro, jeito, timing; o inexplicável)",
               "Status, poder, o que ela representa socialmente", "Estética (gosto de olhar, sem desejo), distinta da sexual"],
         note="A comunidade assexual separa atração sexual, romântica, sensual, estética, platônica e intelectual. Esse recorte é melhor do que o senso comum e encaixa direto como subpropriedades. A subpropriedade de status merece uma distinção: admirar o que a pessoa é (Admiração) não é o mesmo que querer o que ela te dá socialmente (capital social). As duas vêm misturadas, e muita gente se atrai pela segunda sem saber; a régua Peso do status, na Autodescoberta, mede isso.",
         roots=["Atração real, de corpo e de química", "Novidade (a pessoa é nova, e novidade puxa)", "Status que ela me empresta",
                "Proibição (o que não posso me atrai mais)", "Semelhança com alguém do passado"],
         expr=("Diz, demonstra, avança", "Guarda, olha de longe, espera ser notado"),
         selflove="Gosto do meu corpo, da minha cara, do meu jeito?",
         quick="Sinto atração por {nome} (física, sexual, intelectual ou pela química entre nós).",
         deep=["Olhar para {nome} me dá prazer, com ou sem desejo.",
               "Sinto desejo por {nome}.",
               "A cabeça de {nome} (o jeito de pensar, de falar) me atrai."],
         root_q=("Quando sinto atração por {nome}, o que mais pesa?",
                 [("O corpo, o rosto, a presença", "física"), ("A química, o inexplicável", "química"),
                  ("A inteligência, o jeito de pensar", "intelectual"), ("O que a pessoa representa, o status", "status")]),
         # Animal de companhia: a mesma família, sem nada sexual
         animal=dict(quick="Gosto de olhar para {nome}: o jeito, a presença, a química entre nós.",
                     deep=["Olhar para {nome} me dá prazer.",
                           "A presença de {nome} me atrai: o jeito, a energia, o modo de estar.",
                           "Há uma química entre {nome} e eu que não sei explicar."],
                     root_q=("Quando me sinto atraído pela companhia de {nome}, o que mais pesa?",
                             [("A beleza, gosto de olhar", "estética"), ("A química, o inexplicável", "química"),
                              ("O jeito, a personalidade", "jeito"), ("O que {nome} representa para mim", "símbolo")]))),
    dict(slug="paixao", name="Paixão", en="Passion", group="puxam",
         lead="Quanto a pessoa ocupa meu espaço mental.",
         subs=["Frequência de pensamento", "Euforia na presença, abstinência na ausência", "Idealização (vejo mais do que há)",
               "Urgência (preciso ver logo)", "Curiosidade, fascínio (quero saber tudo)", "Obsessão (limerência)"],
         note="A paixão é a propriedade que o tempo mais tende a derrubar: a intensidade obsessiva do começo costuma ceder. Isso não é o amor acabando; é a paixão cedendo lugar ao resto. Veja a página sobre o tempo.",
         roots=["Atração mais novidade", "Limerência (um vazio meu preenchido pela pessoa)", "Intermitência (a pessoa some e volta, e isso pode viciar)",
                "Proibição", "Carência (fome de vínculo apontada para alguém)"],
         expr=("Declara, insiste, aparece sem avisar", "Pensa o tempo todo e não diz; acompanha de longe"),
         selflove="Tenho entusiasmo por mim, pelos meus projetos?",
         quick="{nome} ocupa minha cabeça: penso nessa pessoa com frequência, quero saber dela, sinto falta quando não está.",
         deep=["Penso em {nome} muitas vezes por dia, sem querer.",
               "Quando estou com {nome} sinto euforia; quando não estou, sinto falta física.",
               "Quero saber tudo sobre {nome}."],
         root_q=("Quando penso em {nome} sem parar, o que está por trás?",
                 [("Desejo e novidade", "novidade"), ("Um vazio meu que a pessoa preenche", "limerência"),
                  ("A pessoa some e volta, e isso me prende", "intermitência"), ("A pessoa é proibida ou difícil", "proibição")])),
    dict(slug="admiracao", name="Admiração", en="Admiration", group="puxam",
         lead="O que me eleva na pessoa.",
         subs=["Caráter e valores", "Talento, competência, inteligência", "Conquistas, trajetória", "Estética, estilo, gosto",
               "Coragem, atitude", "Respeito (reconheço sua autonomia, limites, igualdade)", "Orgulho (dela; e de ser visto com ela)",
               "Inspiração (ela me faz querer ser melhor)"],
         note="Admiração é a propriedade que mais se confunde com o amor inteiro e a que mais se divide por dentro: dá para admirar o caráter e não a competência, o talento e não os valores. E dá para amar sem admirar nada: muito amor de família e muito amor longo funcionam assim. Por isso a escala profunda mede as partes separadas.",
         roots=["Mérito real", "Idealização (Paixão disfarçada de admiração)", "Status que a pessoa me empresta",
                "Compensação (admiro nela o que me falta)", "Reputação (o que dizem dela, antes de eu ver)"],
         expr=("Elogia em público, defende, imita", "Admira em silêncio; às vezes nem conta"),
         selflove="Admiro quem me tornei? Respeito meus limites?",
         quick="Admiro {nome}: o caráter, o talento ou o jeito como vive me elevam.",
         deep=["Admiro o caráter e os valores de {nome}.",
               "Admiro a competência, o talento ou a inteligência de {nome}.",
               "{nome} me inspira a ser melhor."],
         root_q=("Quando admiro {nome}, de onde vem a admiração?",
                 [("Do que vi a pessoa fazer e ser", "mérito"), ("De como a imagino; talvez veja mais do que há", "idealização"),
                  ("Do que a pessoa tem e eu não tenho", "compensação"), ("Do que dizem dela, do lugar que ocupa", "reputação")])),
    dict(slug="afeto", name="Afeto", en="Affection", group="aquecem",
         lead="O calor.",
         subs=["Ternura, carinho", "Vontade de cuidar", "Saudade, anseio", "Conforto na presença (descanso perto dela)",
               "Toque não sexual", "Compaixão, empatia (sofro com ela)"],
         note="Afeto é a propriedade que pode seguir crescendo quando o vínculo sobrevive à queda da paixão. Não cresce sozinho: pede cuidado.",
         roots=["Afeto real, construído", "Hábito e familiaridade (conforto do conhecido)", "Pena (compaixão descendente)",
                "Gratidão", "Dever (cuido porque devo)"],
         expr=("Abraça, cuida na frente de todos, resolve", "Cuida em silêncio, nos detalhes, sem anunciar"),
         selflove="Sou gentil comigo quando erro?",
         quick="Sinto carinho por {nome}: ternura, vontade de cuidar, conforto quando estamos juntos.",
         deep=["Sinto ternura por {nome}.",
               "Perto de {nome} eu descanso.",
               "Quando {nome} sofre, eu sofro junto."],
         root_q=("Quando cuido de {nome}, o que me move?",
                 [("Carinho, simplesmente", "afeto"), ("Hábito: sempre cuidei", "hábito"),
                  ("Pena, dó", "pena"), ("Dever ou culpa", "dever")])),
    dict(slug="intimidade", name="Intimidade", en="Intimacy", group="aquecem",
         lead="O quanto nos conhecemos.",
         subs=["Conhecimento mútuo (sei como ela funciona)", "Segredos compartilhados", "Identificação, espelho (me vejo nela)",
               "História compartilhada", "Intimidade física não sexual (dormir junto, silêncio confortável)"],
         note="Intimidade é o estoque do que já se conhece; Abertura é o canal aberto agora. Dá para ter intimidade antiga com canal fechado (casamentos longos, irmãos) e canal aberto sem intimidade (um estranho no avião).",
         roots=["Anos de convivência", "Crise atravessada junto (intimidade acelerada)", "Identificação (a pessoa é parecida comigo)",
                "Intimidade imaginada (sei dela pelo que mostra, não pelo que é)"],
         expr=("Conta tudo, pergunta tudo", "Conhece pelo convívio e pelo silêncio"),
         selflove="Eu me conheço? Sei do que gosto, do que fujo?",
         quick="{nome} e eu nos conhecemos de verdade: sei como funciona, e ela sabe como eu funciono.",
         deep=["Sei como {nome} funciona: o que a alegra, o que a fere, como reage.",
               "{nome} sabe coisas de mim que quase ninguém sabe.",
               "Temos uma história em comum que só nós dois conhecemos."],
         root_q=("De onde vem o que sei de {nome}?",
                 [("De anos de convivência", "convivência"), ("De coisas difíceis que atravessamos juntos", "crise"),
                  ("De como nos parecemos", "identificação"), ("Do que a pessoa mostra; talvez eu imagine o resto", "imaginada")])),
    dict(slug="abertura", name="Abertura", en="Openness", group="aquecem",
         lead="O canal entre nós, nas duas direções.",
         subs=["Saída, abertura sentimental: digo o que sinto; mostro-me vulnerável; falo de qualquer assunto, inclusive conflito; o que escondo",
               "Entrada, receptividade sentimental: escuto sem me defender; aceito o que ela sente por mim; não minimizo o que ela traz; deixo que me mude",
               "Reparação: depois de uma briga, o canal reabre"],
         note="As duas direções andam separadas. Há quem fala tudo e não recebe nada (monólogo) e quem recebe tudo e não diz nada (confessionário). No Teste de Casal, a lacuna entre o que eu sinto e o que você acha que eu sinto nasce quase sempre de saída baixa; a lacuna entre o que você diz e o que eu registro nasce de entrada baixa.",
         roots=["Canal aberto de fato", "Apego evitativo (fecho por padrão)", "Vergonha", "Já fui punido por me abrir",
                "Cultura (homem não fala)", "Desprezo acumulado que fechou o canal"],
         expr=("Conflito direto, às vezes demais", "Evita o conflito; o canal fecha para preservar a paz"),
         selflove="Digo a mim o que sinto, ou escondo de mim também? Aceito elogio e afeto quando recebo?",
         quick="Com {nome} consigo dizer o que sinto e consigo ouvir o que ela sente, inclusive quando é difícil.",
         deep=["Digo a {nome} o que sinto, inclusive o que é frágil ou feio em mim.",
               "Quando {nome} me diz o que sente, eu ouço sem me defender nem corrigir.",
               "Depois de uma briga com {nome}, a conversa volta."],
         root_q=("Quando não digo a {nome} o que sinto, por quê?",
                 [("Não é o caso: eu digo", "aberto"), ("Fecho por padrão, com todo mundo", "evitativo"),
                  ("Vergonha ou medo do julgamento", "vergonha"), ("Já me abri e fui punido, com ela ou com outra pessoa", "punição")])),
    dict(slug="compatibilidade", name="Compatibilidade", en="Compatibility", group="aquecem",
         lead="O quanto nossas vidas encaixam.",
         subs=["De valores: moral e ética, religiosa e espiritual, política",
               "De vida prática: higiene (limpeza, ordem, cuidado com o corpo e a casa), dinheiro, ritmo e energia, estilo de vida (comida, álcool, filhos, lugar)",
               "Íntima: sexual (desejo, frequência, repertório; o encaixe, não a atração)",
               "De convívio: humor, interesses, leveza, estilo de comunicação e de conflito",
               "De projeto: o futuro que cada um quer"],
         note="Compatibilidade não é Admiração. Admirar é olhar para cima; compatibilidade é encaixe, e depende dos dois. Dá para admirar a fé de alguém sem compartilhá-la. Algumas subpropriedades são binárias, não escalas: filhos, religião, o que se come. Chamamos essas de linhas de corte.",
         roots=["Encaixe real", "Semelhança (somos iguais)", "Complementaridade (somos diferentes e isso encaixa)",
                "Adaptação (um de nós se moldou ao outro)", "Negação (fingimos que encaixa)"],
         expr=("Negocia, discute as diferenças", "Cede em silêncio; as diferenças viram mágoa"),
         selflove="Gosto da minha própria companhia? Vivo como acredito?",
         quick="Minha vida e a de {nome} encaixam: valores, ritmo, jeito de viver, o que cada um quer para o futuro.",
         deep=["{nome} e eu temos valores parecidos sobre o que é certo e sobre como viver.",
               "Nosso ritmo de vida (horários, energia, hábitos, dinheiro, cuidado com a casa) combina.",
               "Estar com {nome} é leve: não dá trabalho."],
         root_q=("Quando nossas vidas encaixam, por quê?",
                 [("Somos parecidos", "semelhança"), ("Somos diferentes e isso completa", "complementaridade"),
                  ("Um de nós se adaptou ao outro", "adaptação"), ("Não sei se encaixa; evitamos o assunto", "negação")])),
    dict(slug="confianca", name="Confiança", en="Trust", group="sustentam",
         lead="O quanto me sinto seguro.",
         subs=["Honestidade (ela não me mente)", "Lealdade, fidelidade (ela não me troca)", "Competência (confio no que ela faz)",
               "Previsibilidade (sei o que esperar)", "Segurança emocional (posso ser eu sem punição)", "Segurança física"],
         note="Confiança é a propriedade que mais depende de reputação antes da prova: o que dizem da pessoa pesa antes de qualquer fato. A escala profunda pergunta de onde vem o valor.",
         roots=["O comportamento dela, de fato", "Traição passada com outra pessoa (desconfio por antecipação)",
                "Desconfiança generalizada (desconfio de todo mundo)", "Projeção da minha própria deslealdade"],
         expr=("Cobra prova, interroga", "Vigia em silêncio, checa escondido"),
         selflove="Confio nas minhas decisões? Cumpro o que prometo a mim?",
         quick="Confio em {nome}: não me mente, não me troca, e posso ser eu sem ser punido.",
         deep=["{nome} não me mente.",
               "Sei o que esperar de {nome}; ela é previsível no que importa.",
               "Com {nome} posso ser eu mesmo sem medo de punição."],
         root_q=("Quando desconfio de {nome}, de onde vem?",
                 [("Não desconfio", "confio"), ("De algo que ela fez", "comportamento"),
                  ("De uma traição antiga, com outra pessoa", "trauma"), ("Desconfio de todo mundo", "generalizada")])),
    dict(slug="suporte", name="Suporte", en="Support", group="sustentam",
         lead="O que ela faz por mim e eu por ela.",
         subs=["Emocional", "Prático (ela aparece quando preciso)", "Financeiro, material", "Disponibilidade (ela tem tempo para mim)"],
         note="Cada item de Suporte tem duas direções: dou e recebo. A diferença entre as duas alimenta a Reciprocidade.",
         roots=["Afeto", "Dever", "Moeda de troca (dou para cobrar depois)", "Culpa", "Medo de ser dispensável"],
         expr=("Resolve por ela, assume o controle", "Fica junto, acompanha, espera ser pedido"),
         selflove="Cuido do meu corpo, do meu descanso, do que preciso?",
         quick="{nome} me apoia quando preciso (emocional ou praticamente), e eu a apoio.",
         deep=["Quando preciso, {nome} aparece.",
               "{nome} tem tempo para mim.",
               "Eu apoio {nome} quando ela precisa, mesmo que custe."],
         root_q=("Quando apoio {nome}, o que me move?",
                 [("Carinho", "afeto"), ("Dever", "dever"), ("Para poder cobrar depois", "troca"), ("Medo de não ser mais necessário", "medo")])),
    dict(slug="protecao", name="Proteção", en="Protection", group="sustentam",
         lead="Eu me coloco entre ela e o que a ameaça.",
         subs=["Defesa física (entro na frente)", "Aliança pública (defendo quando falam dela, mesmo quando não está)",
               "Defesa da reputação, do nome, da história dela", "Zelo (vigio o que pode machucá-la antes que aconteça)",
               "Afastar riscos (tiro-a de situações, pessoas, lugares)", "Receber proteção (ela faz isso por mim)"],
         note="Suporte é dar algo a ela; Proteção é ficar entre ela e uma ameaça. A sombra da Proteção é a superproteção, que vira controle e passa a ser Posse: a linha entre 'eu te protejo' e 'eu decido por você' é o ponto em que a pessoa protegida deixa de ser consultada.",
         roots=["Cuidado real", "Propriedade (defendo o que é meu)", "Projeção da minha própria vulnerabilidade",
                "Necessidade de ser necessário", "Controle disfarçado de zelo"],
         expr=("Ataca o terceiro, briga por ela", "Media, blinda, tira-a de cena sem conflito"),
         selflove="Eu me defendo quando me atacam? Saio de onde me machucam?",
         quick="Eu defendo {nome} (na frente dos outros, de riscos, de quem a ameaça), e ela me defende.",
         deep=["Defendo {nome} quando falam dela, mesmo quando não está presente.",
               "Eu me colocaria na frente de um risco para proteger {nome}.",
               "{nome} me protege."],
         root_q=("Quando protejo {nome}, o que está por trás?",
                 [("Cuidado", "cuidado"), ("Ela é minha, defendo o que é meu", "propriedade"),
                  ("Preciso ser necessário", "necessidade"), ("Quero controlar onde ela vai e com quem", "controle")])),
    dict(slug="investimento", name="Investimento", en="Investment", group="sustentam",
         lead="O que eu gasto nela.",
         subs=["Tempo", "Dinheiro", "Energia emocional", "Prioridade (ela passa na frente de quê?)",
               "Custo de oportunidade (o que deixo de viver por ela)", "Sacrifício (o que abri mão)"],
         note="Investimento alto com Reciprocidade baixa é uma das combinações que a escala destaca: dar muito a quem retribui pouco.",
         roots=["Amor", "Custo afundado (já investi demais para sair)", "Culpa e dever", "Medo de ficar só", "Orgulho de não desistir"],
         expr=("Dá e anuncia, cobra retorno", "Dá em silêncio e contabiliza por dentro"),
         selflove="Gasto tempo e dinheiro em mim sem culpa?",
         quick="Invisto muito em {nome}: tempo, energia, dinheiro, prioridade sobre outras coisas da minha vida.",
         deep=["Dou a {nome} uma parte grande do meu tempo e da minha energia.",
               "{nome} passa na frente de outras pessoas e planos da minha vida.",
               "Já abri mão de coisas importantes por {nome}."],
         root_q=("Quando invisto em {nome}, o que me move?",
                 [("Amor", "amor"), ("Já investi demais para parar", "custo afundado"),
                  ("Culpa ou dever", "dever"), ("Medo de ficar só", "medo")]),
         quick_root=True),
    dict(slug="compromisso", name="Compromisso", en="Commitment", group="sustentam",
         lead="A decisão de ficar.",
         subs=["Intenção de permanecer", "Planos de futuro juntos", "Exclusividade acordada (não desejada: acordada)",
               "Resistência a alternativas", "Obrigação, dever (fico porque devo)", "Hábito, inércia (fico porque sempre fiquei)"],
         note="Compromisso alto com Compatibilidade baixa é o retrato de quem fica por hábito. A escala destaca essa combinação.",
         roots=["Decisão", "Inércia e hábito", "Obrigação", "Falta de alternativas", "Custo afundado", "Medo do julgamento de quem vai saber"],
         expr=("Briga para ficar", "Fica quieto e vai embora por dentro"),
         selflove="Mantenho o que decido para mim?",
         quick="Decidi ficar com {nome}: pretendo continuar, faço planos com ela, resisto a alternativas.",
         deep=["Pretendo manter {nome} na minha vida por muito tempo.",
               "Faço planos de futuro que incluem {nome}.",
               "Mesmo com alternativas, eu escolheria {nome} de novo."],
         root_q=("Por que fico com {nome}?",
                 [("Porque escolho", "decisão"), ("Porque sempre fiquei", "hábito"),
                  ("Porque devo", "obrigação"), ("Porque não vejo alternativa", "alternativas")]),
         quick_root=True),
    dict(slug="posse", name="Posse", en="Possession", group="apertam",
         lead="O quanto quero que ela seja minha.",
         subs=["Ciúme", "Exclusividade desejada (quero ser o único)", "Controle (quero saber onde, com quem)",
               "Medo de perda", "Comparação com terceiros", "Territorialidade (meu lugar, meu grupo, minha pessoa)"],
         note="Ciúme é um nome só para pelo menos sete mecanismos: propriedade, medo de perder, comparação, escassez, trauma de traição, projeção e roteiro cultural. A página de mecanismos abre cada um.",
         roots=["Propriedade (ela é minha)", "Medo de perder", "Comparação (valor próprio baixo)", "Escassez (medo de dividir tempo e atenção)",
                "Trauma de traição", "Projeção (meu próprio desejo de sair)", "Roteiro cultural (ciúme é prova de amor)"],
         expr=("Confronto, proibição, cena", "Retraimento, mágoa guardada, regras não ditas"),
         selflove="Me controlo com rigidez punitiva?",
         quick="Quero {nome} só para mim: sinto ciúme, quero saber onde está e com quem, tenho medo de perder.",
         deep=["Sinto ciúme de {nome}.",
               "Quero saber onde {nome} está e com quem.",
               "Me comparo com outras pessoas da vida de {nome}."],
         root_q=("Quando {nome} sai sem avisar, o que vem primeiro?",
                 [("Raiva: não me pediu", "propriedade"), ("Medo: e se ela for embora", "medo de perder"),
                  ("Inferioridade: e se encontrar alguém melhor", "comparação"), ("Falta: queria esse tempo para mim", "escassez")]),
         quick_root=True),
    dict(slug="dependencia", name="Dependência", en="Dependence", group="apertam",
         lead="O quanto preciso dela.",
         subs=["Emocional (não me regulo sem ela)", "Prática, financeira", "Social (meu círculo é o dela)",
               "Identitária (quem sou eu sem ela?)", "Fusão (nós dois virou um)"],
         note="Posse e Dependência são irmãs e não gêmeas: posse é 'quero te ter'; dependência é 'não consigo sem você'. Posse alta com dependência baixa é controle; dependência alta com posse baixa é abandono de si.",
         roots=["Carência (fome de ser cuidado)", "Apego ansioso", "Falta de rede própria", "Identidade fundida",
                "Dependência material", "Aprendizado (sem ela não dou conta)"],
         expr=("Exige presença, cobra", "Gruda, anula-se, espera"),
         selflove="Preciso de aprovação externa para me sentir ok?",
         quick="Preciso de {nome}: sem essa pessoa não me regulo, meu círculo é o dela, não sei bem quem sou sem ela.",
         deep=["Quando {nome} não está, eu não funciono direito.",
               "Minha vida social depende de {nome}.",
               "Não sei quem eu seria sem {nome}."],
         root_q=("Quando sinto que preciso de {nome}, o que é?",
                 [("Fome de ser cuidado", "carência"), ("Medo de ser abandonado", "apego ansioso"),
                  ("Não tenho outras pessoas", "rede"), ("Dependo na prática: dinheiro, casa, rotina", "material")])),
    dict(slug="liberdade", name="Liberdade", en="Freedom", group="apertam",
         lead="Quanto eu continuo sendo eu dentro do vínculo.",
         subs=["De ser eu mesmo (meu humor, meu jeito, minha personalidade, sem encolher)", "Social (posso falar com e ver outras pessoas)",
               "Sexual e afetiva (posso ter outras pessoas, quando é isso que quero e que foi combinado)",
               "De escolhas de vida (trabalho, lugar, tempo, dinheiro)", "De opinião (posso discordar sem punição)",
               "De ir embora (eu poderia sair sem catástrofe; ficar é escolha)"],
         note="Liberdade é o lado recebido da Posse: como a Posse do outro é sentida por dentro. Liberdade baixa é 'me sinto preso', e sentir-se preso pode ser várias coisas ao mesmo tempo: preso como pessoa, preso socialmente, preso sexualmente, preso na vida, preso por não poder sair. Nem tudo vem do outro: dá para se prender sozinho com culpa, dever ou dependência. No Teste de Casal, a minha Liberdade cruza direto com a Posse do outro.",
         roots=["Liberdade real", "Controle do outro (a Posse dele)", "Minha própria culpa ou dever (eu me prendo)",
                "Dependência (não consigo sair, então me sinto preso)", "Roteiro cultural (relacionamento é assim)", "Medo de ficar só"],
         expr=("Reclama, briga por espaço, ameaça sair", "Encolhe, finge que está tudo bem, vai embora por dentro"),
         selflove="Eu me permito ser quem sou? Me dou espaço para mudar?",
         quick="Com {nome} continuo sendo eu: posso ser do meu jeito, ver outras pessoas, decidir minha vida, discordar.",
         deep=["Com {nome} posso ser do meu jeito, com meu humor e minha personalidade, sem encolher.",
               "Posso ver e falar com outras pessoas sem que isso vire problema com {nome}.",
               "Se quisesse, eu poderia sair dessa relação sem catástrofe."],
         root_q=("Quando me sinto preso com {nome}, de onde vem?",
                 [("Não me sinto preso", "livre"), ("Ela controla, cobra, proíbe", "controle"),
                  ("Eu mesmo me prendo, por culpa ou dever", "culpa"), ("Não consigo sair: dependo", "dependência")])),
    dict(slug="temporalidade", name="Temporalidade", en="Time", group="tempo",
         lead="A forma do vínculo no tempo.",
         subs=["Duração (há quanto tempo)", "Frequência de contato", "Ritmo (intenso-curto vs. lento-longo)",
               "Fase (começo, auge, platô, declínio, retomada)", "Projeção de futuro (me vejo com ela daqui a 10 anos?)",
               "Nostalgia (amo quem ela foi)", "Novidade (quanto ainda há de novo entre nós)", "Monotonia (a rotina que apaga)"],
         note="O tempo não é só uma família; é uma força que age sobre todas as outras, e age mais forte sobre a Paixão. A página sobre o tempo mostra o que ele faz e o que sustenta.",
         roots=["Duração real", "Nostalgia (amo quem a pessoa foi, não quem é)", "Projeção (amo quem ela vai ser)", "Hábito"],
         expr=("Marca datas, cobra futuro", "Deixa o tempo passar sem nomear a fase"),
         selflove="Como me vejo daqui a 10 anos? Tenho saudade de quem fui?",
         quick="{nome} é parte da minha história e do meu futuro: temos tempo juntos, contato frequente e ainda há novidade entre nós.",
         deep=["{nome} e eu temos uma história longa, ou intensa, ou as duas coisas.",
               "Me vejo com {nome} daqui a dez anos.",
               "Ainda há coisas novas entre {nome} e eu; não caímos na rotina."],
         root_q=("Quando penso no tempo com {nome}, o que pesa mais?",
                 [("O que vivemos", "história"), ("O que fomos; tenho saudade", "nostalgia"),
                  ("O que ainda vamos ser", "projeção"), ("A rotina; o tempo passou sem eu notar", "hábito")])),
    dict(slug="reciprocidade", name="Reciprocidade", en="Reciprocity", group="tempo",
         lead="O que acho que volta.",
         subs=["Percepção de ser amado", "Equilíbrio de esforço (quem corre mais atrás)", "Gratidão",
               "Dívida, culpa (sinto que devo a ela)", "Assimetria conhecida (sei que ela sente menos; ou mais)"],
         note="Reciprocidade é percepção, não medida: o Teste de Casal é o lugar onde ela é comparada com o que o outro de fato sente.",
         roots=["Equilíbrio real", "Autoestima baixa (ela não pode gostar de mim)", "Expectativa alta demais", "Contabilidade (conto o que dou)"],
         expr=("Cobra retorno", "Contabiliza em silêncio"),
         selflove="Sinto que mereço o que recebo?",
         quick="O que sinto por {nome} volta: sinto-me amado por ela, e o esforço entre nós é equilibrado.",
         deep=["Sinto que {nome} gosta de mim tanto quanto eu dela.",
               "O esforço entre {nome} e eu é equilibrado; ninguém corre muito mais atrás.",
               "Não sinto que devo nada a {nome}, nem que ela me deve."],
         root_q=("Quando sinto que {nome} retribui menos, por quê?",
                 [("Não sinto isso: é equilibrado", "equilíbrio"), ("Acho que ninguém poderia gostar tanto de mim", "autoestima"),
                  ("Espero mais do que seria justo", "expectativa"), ("Conto o que dou e o que recebo", "contabilidade")])),
    dict(slug="sombras", name="Sombras", en="Shadows", group="pesa", reverse=True,
         lead="O que compõe o vínculo com sinal negativo.",
         subs=["Mágoa, ressentimento acumulado", "Rivalidade, competição", "Medo (de rejeição, de intimidade, de perder)", "Raiva",
               "Desprezo (o mais corrosivo dos quatro cavaleiros de Gottman)", "Tédio", "Pena, dó", "Vergonha (de estar com ela; ou de quem sou perto dela)"],
         note="Um perfil sem sombras é cartão de felicitação, não retrato. O vínculo real tem mágoa, medo e rivalidade misturados, e muitas vezes é isso que explica o resto. No radar, as Sombras não são uma ponta a mais: são a camada cinza que escurece as outras.",
         roots=["Mágoas não reparadas", "Rivalidade (competimos)", "Medo (de perder, de rejeição, de intimidade)", "Desprezo", "Tédio", "Vergonha"],
         expr=("Explosão, crítica", "Frieza, desprezo em silêncio, bloqueio"),
         selflove="Vergonha, autocrítica, autodesprezo, autoabandono: quanto disso há em mim?",
         quick="Entre {nome} e eu há sombras: mágoa acumulada, rivalidade, medo, raiva, desprezo, tédio ou vergonha.",
         deep=["Guardo mágoa de {nome}.",
               "Sinto raiva, desprezo ou tédio em relação a {nome} com alguma frequência.",
               "Tenho medo (de perder {nome}, de me aproximar demais, de ser rejeitado)."],
         root_q=("A sombra mais presente entre {nome} e eu é:",
                 [("Mágoa não resolvida", "mágoa"), ("Medo", "medo"), ("Rivalidade ou desprezo", "desprezo"), ("Tédio", "tédio")])),
]

PROP_BY = {p["slug"]: p for p in PROPS}
assert len(PROPS) == 18

# Item de expectativa (versão profunda), igual para todas as famílias
EXPECT_Q = "Nisto, {nome} foi, comparada ao que eu esperava:"
EXPECT_OPTS = [("Muito pior", -2), ("Pior", -1), ("Como eu esperava", 0), ("Melhor", 1), ("Muito melhor", 2)]
WEIGHT_Q = "Quanto isso importa para mim neste vínculo?"

# Termômetro de disponibilidade (antes de toda escala)
THERMO = [
    dict(q="Tive uma ruptura, perda ou luto recente.", reverse=True),
    dict(q="Estou na defensiva com as pessoas agora.", reverse=True),
    dict(q="Consigo imaginar deixar alguém novo entrar na minha vida.", reverse=False),
    dict(q="Confio nas pessoas em geral, neste momento.", reverse=False),
    dict(q="Sinto falta de alguém que cuide de mim.", reverse=False, needy=True),
]

RELATIONS = [
    ("amigo", "Amizade"), ("parceiro", "Romance"), ("familia", "Família"), ("fa", "Ídolo ou fã"),
    ("colega", "Colega ou sócio"), ("ex", "Ex"), ("animal", "Animal de companhia"), ("outro", "Outro"),
]

# ---------------------------------------------------------------------------
# Tipos de amor: perfis-padrão (0–10; só as propriedades que definem o tipo)
# ---------------------------------------------------------------------------
TYPES = [
    dict(slug="eros", name="Eros", origin="grego", profile=dict(atracao=9, paixao=9),
         text="Atração e Paixão altas. O amor que puxa, do corpo e da cabeça."),
    dict(slug="philia", name="Philia", origin="grego", profile=dict(compatibilidade=8, confianca=8, abertura=8, atracao=1, posse=1),
         text="A amizade: Compatibilidade, Confiança e Abertura altas, Atração perto de zero, Posse baixa."),
    dict(slug="storge", name="Storge", origin="grego", profile=dict(afeto=8, compromisso=8, temporalidade=9, atracao=0),
         text="O amor de família: Afeto, Compromisso e tempo longo. Não precisa de admiração nem de atração."),
    dict(slug="agape", name="Agape", origin="grego", profile=dict(suporte=9, afeto=8, reciprocidade=3, posse=1),
         text="Suporte e Afeto altos sem esperar retorno. O amor que dá."),
    dict(slug="ludus", name="Ludus", origin="latim", profile=dict(atracao=8, compatibilidade=7, compromisso=1, posse=1),
         text="Atração e convívio leve, Compromisso zero. O amor-jogo."),
    dict(slug="pragma", name="Pragma", origin="grego", profile=dict(compromisso=8, investimento=8, compatibilidade=7, paixao=3),
         text="Compromisso, Investimento e Compatibilidade com Paixão baixa. O amor que escolhe e constrói."),
    dict(slug="mania", name="Mania", origin="grego", profile=dict(paixao=9, posse=9, dependencia=8, liberdade=3),
         text="Paixão, Posse e Dependência altas. O amor que consome."),
    dict(slug="consumado", name="Amor consumado", origin="Sternberg", profile=dict(intimidade=8, paixao=8, compromisso=8),
         text="Intimidade, Paixão e Compromisso altos ao mesmo tempo. Pode ser difícil de manter: o tempo pode mexer num dos três."),
    dict(slug="companheiro", name="Amor companheiro", origin="Sternberg, Hatfield", profile=dict(intimidade=8, afeto=8, compromisso=8, confianca=8, paixao=3),
         text="Intimidade, Afeto, Confiança e Compromisso altos com Paixão baixa. O amor de quem ficou."),
    dict(slug="romantico", name="Amor romântico", origin="Sternberg", profile=dict(intimidade=8, paixao=8, compromisso=3),
         text="Intimidade e Paixão altas sem decisão de futuro."),
    dict(slug="paixao-cega", name="Paixão cega", origin="Sternberg", profile=dict(paixao=9, intimidade=2, compromisso=2),
         text="Paixão alta sem intimidade nem compromisso. A limerência."),
    dict(slug="vazio", name="Amor vazio", origin="Sternberg", profile=dict(compromisso=8, paixao=1, intimidade=2),
         text="Compromisso alto com o resto baixo. Fica-se por decisão, por hábito ou por dever."),
    dict(slug="fa", name="Amor de fã", origin="parassocial", profile=dict(admiracao=9, paixao=7, investimento=6, reciprocidade=0, intimidade=2),
         text="Admiração, Paixão e Investimento altos, Reciprocidade zero, Intimidade imaginada."),
    dict(slug="mentor", name="Mentor e aprendiz", origin="relação", profile=dict(admiracao=9, suporte=7, confianca=7, atracao=0),
         text="Admiração alta com Suporte e Confiança. Sem atração, sem posse."),
    dict(slug="animal", name="Animal de companhia", origin="relação", profile=dict(afeto=9, suporte=8, confianca=9, atracao=0, abertura=5),
         text="Afeto, Suporte e Confiança altíssimos, Atração zero. Amor pleno pelo modelo, sem reciprocidade verbal."),
    dict(slug="ex", name="Amor residual", origin="relação", profile=dict(temporalidade=8, compromisso=1, paixao=3, sombras=5),
         text="Tempo e nostalgia altos, Compromisso zero, sombras no meio. O que fica de um ex."),
    dict(slug="conhecido", name="Gostar", origin="Sternberg", profile=dict(intimidade=5, paixao=1, compromisso=1, afeto=4),
         text="Alguma intimidade, pouco do resto. O começo de tudo, ou o que não passou disso."),
]

# Flags do retrato: combinações notáveis (cond em JS no motor; aqui só texto e chaves)
PORTRAIT_FLAGS = [
    dict(id="posse-confianca", when=[("posse", ">=", 7), ("confianca", "<=", 4)],
         text="Posse alta com Confiança baixa: você segura o que não confia que fica. Ciúme sem segurança pode vir de medo de perder, de trauma ou de algo que a pessoa fez. Nada disso dá direito de vigiar ou controlar."),
    dict(id="investimento-reciprocidade", when=[("investimento", ">=", 7), ("reciprocidade", "<=", 4)],
         text="Investimento alto com Reciprocidade baixa: você dá muito a quem, na sua percepção, devolve pouco. Vale checar no Teste de Casal se a percepção bate."),
    dict(id="paixao-abertura", when=[("paixao", ">=", 7), ("abertura", "<=", 4)],
         text="Paixão alta com Abertura baixa: a pessoa ocupa sua cabeça, mas o canal entre vocês está fechado. Boa parte do que você sente pode ser idealização."),
    dict(id="compromisso-compatibilidade", when=[("compromisso", ">=", 7), ("compatibilidade", "<=", 4)],
         text="Compromisso alto com Compatibilidade baixa: você decidiu ficar numa vida que não encaixa. Hábito, dever ou medo de ficar só costumam estar por trás."),
    dict(id="dependencia-liberdade", help=True, when=[("dependencia", ">=", 7), ("liberdade", "<=", 4)],
         text="Dependência alta com Liberdade baixa: você precisa de quem te prende. É a combinação mais difícil de sair, e a que mais merece conversa com alguém de fora."),
    dict(id="liberdade", help=True, when=[("liberdade", "<=", 3)],
         text="Liberdade baixa: você se sente preso. O item de raiz diz se quem prende é a pessoa ou você mesmo."),
    dict(id="admiracao-afeto", when=[("admiracao", ">=", 8), ("afeto", "<=", 3)],
         text="Admiração sem calor: você olha para cima, mas não há ternura. É amor de fã ou de aprendiz, legítimo, e diferente do que costuma se chamar de amor."),
    dict(id="afeto-admiracao", when=[("afeto", ">=", 8), ("admiracao", "<=", 3)],
         text="Afeto sem admiração: você ama sem admirar nada. É muito mais comum do que se diz, e é amor."),
    dict(id="protecao-liberdade", help=True, when=[("protecao", ">=", 8), ("liberdade", "<=", 4)],
         text="Proteção alta com Liberdade baixa: a proteção pode ter virado controle. A pessoa protegida ainda é consultada?"),
    dict(id="sombras", when=[("sombras", ">=", 6)],
         text="Sombras altas: mágoa, medo, rivalidade ou desprezo pesam neste vínculo. Elas não anulam o resto, mas explicam muito dele."),
    dict(id="posse-liberdade", when=[("posse", ">=", 7), ("liberdade", ">=", 8)],
         text="Posse alta com Liberdade alta: você quer segurar e, ao mesmo tempo, se sente livre. Vale perguntar se a pessoa sente a mesma liberdade do lado dela."),
]

# Nota de modulador a partir das raízes marcadas
ROOT_NOTES = {
    "medo de perder": "Você marcou medo de perder como raiz da Posse. Na Love Theory, quem tem apego ansioso pode marcar Posse mais alto do que o vínculo justifica. Se você se reconhece nisso, leve em conta ao ler o valor. É uma hipótese da teoria, não uma correção medida.",
    "propriedade": "Você marcou propriedade como raiz da Posse: o que dispara é a autonomia da pessoa, não um rival. É a raiz que mais pede conversa sobre regras e sobre o que foi combinado de fato. Combinado se faz a dois e qualquer um pode desfazer. Exigir permissão ou obediência é controle.",
    "comparação": "Você marcou comparação como raiz da Posse. Essa raiz fala de valor próprio, não da pessoa: o Autoamor pode mostrar de onde vem.",
    "escassez": "Você marcou escassez como raiz da Posse: medo de dividir tempo e atenção. Costuma resolver com prioridade combinada, não com exclusividade.",
    "trauma": "Você marcou uma traição antiga como raiz da desconfiança. Parte da flag pode estar em quem leu: a pessoa de hoje pode estar pagando por outra. Isso não vale para o que a pessoa de hoje fez: ameaça, controle ou agressão é fato, não leitura.",
    "generalizada": "Você desconfia de todo mundo. Isso é um modulador seu, não um dado sobre a pessoa; o retrato de Confiança sai mais baixo do que o real.",
    "custo afundado": "Você investe porque já investiu demais. É o efeito do custo afundado, próximo do que Rusbult chama de investimento: pesa na decisão de ficar, e não é o mesmo que amor.",
    "hábito": "Você fica por hábito. Não é um erro; é um dado. Compromisso por inércia costuma andar com Compatibilidade de convívio baixa.",
    "obrigação": "Você fica por dever. O item de Liberdade diz se o dever vem de fora ou de você.",
    "carência": "Você marcou carência como raiz da Dependência. Carência alta responde sim a quase tudo: leia os valores altos deste retrato com um desconto.",
    "limerência": "Você marcou um vazio seu como raiz da Paixão. É a limerência: a pessoa preenche algo que talvez precise ser preenchido de outro jeito.",
    "intermitência": "A pessoa some e volta, e isso te prende. Intermitência reacende a Paixão por ansiedade, não por desejo. É a versão tóxica da novidade.",
    "culpa": "Você marcou culpa ou dever como o que prende. Pode vir de você, ou pode ter sido ensinado por quem usa a culpa para segurar. Se a pessoa ameaça, vigia ou proíbe, não é você.",
    "controle": "Você se sente preso porque a pessoa controla. Controle de com quem você fala, do seu dinheiro, do seu celular ou da sua roupa é linha vermelha, não um traço para comparar. Se você tem medo da pessoa, não faça o Teste de Casal com ela: o Ficar ou ir? e o aviso completo mostram onde procurar ajuda.",
}

# ---------------------------------------------------------------------------
# Heurística: red e green flags
# ---------------------------------------------------------------------------
FLAGS = [
    dict(sign="red", text="Fala mal de todos os ex", props=["confianca", "sombras"], kind="caráter", false_when="quando houve abuso real; aí não é flag, é relato"),
    dict(sign="green", text="Trata bem quem não pode lhe dar nada", props=["admiracao", "suporte"], kind="caráter", false_when="quando é performance para plateia"),
    dict(sign="red", text="Olha o celular do outro", props=["posse", "confianca"], kind="dinâmica", false_when="quando os dois combinaram por vontade própria, vale para os dois lados e qualquer um pode voltar atrás"),
    dict(sign="green", text="Pede desculpa e muda", props=["abertura", "confianca"], kind="caráter", false_when="quando pede desculpa e não muda: aí é red"),
    dict(sign="red", text="Isola a pessoa dos amigos", props=["posse", "dependencia", "liberdade"], kind="dinâmica", false_when="quase nunca é falsa"),
    dict(sign="green", text="Comemora as conquistas do outro sem competir", props=["admiracao", "sombras"], kind="caráter", false_when="raramente é falsa"),
    dict(sign="red", text="Intensidade enorme na primeira semana", props=["paixao", "confianca"], kind="dinâmica", false_when="quando os dois estão no mesmo ritmo e dizem isso"),
    dict(sign="green", text="Mantém amizades longas", props=["temporalidade", "compromisso"], kind="compatibilidade", false_when="quando as amizades são de conveniência"),
    dict(sign="red", text="Nunca está errado", props=["abertura", "sombras"], kind="caráter", false_when="quase nunca é falsa"),
    dict(sign="green", text="Diz 'não sei' sem vergonha", props=["abertura", "confianca"], kind="caráter", false_when="raramente é falsa"),
    dict(sign="red", text="Promete e não cumpre o pequeno", props=["confianca", "compromisso"], kind="caráter", false_when="num momento de crise ou luto"),
    dict(sign="green", text="Lembra do que você disse de passagem", props=["investimento", "intimidade"], kind="dinâmica", false_when="quando lembra para usar depois"),
    dict(sign="red", text="Faz você se sentir louco por sentir o que sente", props=["confianca", "sombras"], kind="dinâmica", false_when="quase nunca é falsa"),
    dict(sign="green", text="Dá espaço sem sumir", props=["posse", "suporte", "liberdade"], kind="dinâmica", false_when="quando o espaço é desinteresse"),
    dict(sign="red", text="Decide por você 'para te proteger'", props=["protecao", "liberdade", "posse"], kind="dinâmica", false_when="num risco real e imediato"),
    dict(sign="green", text="Discorda de você sem punir nem fechar", props=["abertura", "liberdade"], kind="dinâmica", false_when="raramente é falsa"),
]

# ---------------------------------------------------------------------------
# Moduladores
# ---------------------------------------------------------------------------
MODULATORS = [
    ("Estilo de apego", "Ansioso eleva Posse, Dependência e Paixão; evitativo rebaixa Abertura, Intimidade e a Dependência declarada; seguro lê os valores mais perto do real.", "Bowlby, Ainsworth; adultos: Hazan e Shaver, escala ECR"),
    ("Personalidade", "Neuroticismo eleva Posse e Sombras; extroversão eleva Compatibilidade e a necessidade de contato; abertura à experiência eleva a tolerância à novidade e rebaixa a tolerância à monotonia. As réguas basais da Autodescoberta medem isso.", "Big Five"),
    ("Papel de gênero", "O roteiro atribuído ao gênero decide quem deve prover, cuidar, iniciar, ceder, proteger e se emocionar. Infla ou rebaixa Suporte, Proteção e Abertura sentimental; homens no papel esperado marcam saída de Abertura mais baixa.", "Teoria dos papéis sociais (Eagly)"),
    ("Agressividade e pacificidade", "Não muda quanto se sente, muda como sai: o agressivo confronta, proíbe, ataca o terceiro; o pacífico cala, evita o conflito, guarda mágoa. É o principal traço de expressão.", "Big Five (amabilidade); Buss e Perry"),
    ("Experiências e traumas", "Traição anterior rebaixa Confiança e eleva Posse; abandono eleva Dependência; abuso confunde Afeto com Medo.", "clínica"),
    ("Momento de vida", "Luto, estresse, mudança, fase hormonal alteram tudo temporariamente. É por isso que o retrato é datado.", ""),
    ("Disponibilidade para conexão", "O estado, não o traço: quão traumatizada ou aberta a pessoa está agora. Fechada, rebaixa Abertura, Confiança e Paixão em todo mundo que mede. O termômetro antes de cada escala mede isso.", "Janela de tolerância (Siegel)"),
    ("Carência", "Fome de vínculo: não é falta de contato (isso é solidão), é falta de ser cuidado. Infla Dependência, Paixão, Investimento e Posse; rebaixa a exigência. É o polo oposto do fechamento no termômetro.", "Apego ansioso; privação afetiva"),
    ("Cultura e religião", "Definem o que pode ser chamado de amor, o que é permitido sentir, o que é vergonha.", "antropologia"),
    ("Modelos de referência", "Como os pais amavam (ou não) vira o molde do 'normal'.", ""),
    ("Autoestima e amor-próprio", "Baixo amor-próprio infla Dependência e Reciprocidade negativa ('ela não pode gostar de mim'). É a ponte para o Autoamor.", "Neff, Rosenberg"),
    ("Orientação e sexualidade", "Define quais subpropriedades de Atração existem para a pessoa.", ""),
    ("Valores relacionais", "Monogamia e não-monogamia mudam a leitura de Posse e de Exclusividade.", ""),
    ("Neurodivergência", "Altera a leitura de sinais, a necessidade de previsibilidade, a forma da intimidade.", ""),
]

# ---------------------------------------------------------------------------
# Mecanismos: o caso do ciúme
# ---------------------------------------------------------------------------
JEALOUSY = [
    ("Propriedade", "ela é minha, direito adquirido", "Indignação, raiva", "A autonomia dela: fez algo sem me pedir. Não precisa de rival", "Obediência, regra", "Proibir, brigar, punir", "Regras 'combinadas', frieza, chantagem silenciosa"),
    ("Medo de perder", "apego ansioso, história de abandono", "Pânico, tristeza antecipada", "Ausência, demora, qualquer terceiro, até um hobby", "Garantia ('me diz que não vai embora')", "Cobrança, cena, ultimato", "Grude, mensagens, checar se está online, anular-se"),
    ("Comparação", "valor próprio baixo", "Inferioridade, vergonha", "Um rival específico com uma qualidade que eu não tenho", "Ser escolhido; eliminar o rival", "Desdenhar o rival, provocar, competir", "Diminuir-se, testar ('você preferia ele, né?')"),
    ("Escassez", "medo de dividir tempo e atenção", "Ressentimento, falta", "Tempo gasto com amigos, família, trabalho, telas", "Mais tempo e prioridade", "Competir com os amigos, exigir", "Mágoa acumulada, cobrança indireta, 'tudo bem' que não está"),
    ("Trauma de traição", "", "Hipervigilância, alerta", "O gatilho exato do passado (mesma hora, mesma desculpa)", "Prova de que não vai repetir", "Interrogatório", "Vasculhar escondido"),
    ("Projeção", "o próprio desejo de sair", "Culpa invertida", "O próprio impulso", "Alívio da culpa acusando", "Acusação", "Acusação em tom de pergunta"),
    ("Roteiro cultural", "ciúme é prova de amor", "Performance; às vezes nada", "A falta de ciúme do outro ('você não liga?')", "Sentir-se amado", "Cena encenada", "Mágoa por não receber ciúme"),
]

EXPRESSION = [
    ("Posse", "Confronto, proibição, cena", "Retraimento, mágoa guardada, regras não ditas"),
    ("Proteção", "Ataca o terceiro, briga por ela", "Media, blinda, tira-a de cena sem conflito"),
    ("Sombras (raiva)", "Explosão, crítica", "Frieza, desprezo em silêncio, bloqueio"),
    ("Abertura", "Conflito direto, às vezes demais", "Evita o conflito; o canal fecha para preservar a paz"),
    ("Suporte", "Resolve por ela, assume o controle", "Fica junto, acompanha, espera ser pedido"),
    ("Compromisso", "Briga para ficar", "Fica quieto e vai embora por dentro"),
    ("Liberdade baixa", "Reclama, ameaça sair", "Encolhe, finge que está tudo bem"),
    ("Reciprocidade baixa", "Cobra", "Contabiliza em silêncio"),
]

# ---------------------------------------------------------------------------
# Teorias de referência
# ---------------------------------------------------------------------------
THEORIES = [
    ("Teoria Triangular do Amor", "Sternberg (1986)", "O esqueleto de três lados que a Love Theory expande para dezoito."),
    ("Cores do Amor", "John Alan Lee (1973); escala de Hendrick e Hendrick", "Os seis estilos como tipos."),
    ("Escalas de Gostar e Amar", "Zick Rubin (1970)", "A primeira escala de amor psicométrica; separa gostar de amar."),
    ("Escala de Amor Apaixonado (Passionate Love Scale)", "Hatfield e Sprecher (1986)", "Mede a família Paixão."),
    ("Amor apaixonado e amor companheiro", "Hatfield", "Dois polos do tempo."),
    ("Teoria do Apego", "Bowlby, Ainsworth; Hazan e Shaver (1987); ECR", "O modulador principal."),
    ("Modelo de Investimento", "Rusbult (1980)", "Satisfação, alternativas e investimento geram compromisso. Funda Investimento e Compromisso."),
    ("Teoria da Equidade", "Walster, Hatfield", "Funda Reciprocidade."),
    ("Os três sistemas", "Helen Fisher", "Desejo, atração e apego como circuitos separados."),
    ("Limerência", "Dorothy Tennov (1979)", "A sombra da Paixão."),
    ("Ciúme evolutivo", "David Buss", "Por que o ciúme existe; a raiz 'propriedade' vista pela biologia. Diferenças de sexo contestadas."),
    ("Tipos de ciúme", "Buunk (1997)", "Reativo, ansioso, possessivo (também chamado de preventivo): três raízes do caso-modelo."),
    ("Equifinalidade e multifinalidade", "Cicchetti e Rogosch (1996)", "Raízes diferentes, mesmo valor; mesma raiz, comportamentos diferentes."),
    ("Agressividade como traço", "Buss e Perry (1992)", "O traço de expressão principal."),
    ("Os Quatro Cavaleiros", "John Gottman", "Crítica, desprezo, defensividade, bloqueio: as Sombras da relação."),
    ("Heurísticas e vieses", "Tversky e Kahneman; efeito halo, Thorndike (1920)", "Por que as flags erram: halo, disponibilidade, representatividade."),
    ("A Arte de Amar", "Erich Fromm (1956)", "Amor como ação e habilidade: cuidado, responsabilidade, respeito, conhecimento."),
    ("Tudo sobre o amor", "bell hooks (2000)", "Amor como verbo."),
    ("Autocompaixão", "Kristin Neff", "Base do Autoamor."),
    ("Relações parassociais", "Horton e Wohl (1956); McCutcheon", "Base do amor de fã."),
    ("Tipos de amizade", "Aristóteles, Ética a Nicômaco", "Utilidade, prazer, virtude."),
    ("Escala de Kinsey", "Kinsey (1948)", "A régua de orientação da Autodescoberta."),
    ("Klein Sexual Orientation Grid (grade de orientação sexual de Klein)", "Fritz Klein (1978; artigo de 1985)", "Orientação em várias dimensões e no tempo."),
    ("Experiences in Close Relationships (ECR), Experiências em Relações Próximas", "Brennan, Clark e Shaver (1998)", "Ansiedade e evitação como duas réguas de apego."),
    ("Modelo de autoexpansão", "Aron et al. (2000)", "Atividades novas e estimulantes a dois melhoraram a qualidade relatada da relação."),
    ("Adaptação hedônica", "Brickman e Campbell (1971)", "Uma explicação para a Paixão tender a cair: a gente se acostuma com o que se repete."),
    ("Sexo no cativeiro", "Esther Perel (2006)", "Desejo precisa de distância e mistério."),
    ("Aprovação da rede social", "Sprecher e Felmlee; Sinclair et al. (2014)", "O que dizem de nós prevê duração; o efeito Romeu e Julieta não se replicou."),
    ("Linguagens do amor", "Gary Chapman", "Popular; evidência fraca (Impett et al., 2024)."),
]

# ---------------------------------------------------------------------------
# Autodescoberta: 18 réguas com ficha
# ---------------------------------------------------------------------------
# presumed: índice (0–4) da posição presumida pela sociedade; None = depende (explicado na ficha)
SLIDER_GROUPS = [
    ("orientacao", "Orientação e atração"),
    ("identidade", "Identidade e papel"),
    ("sexualidade", "Sexualidade e desejo"),
    ("base", "Base: temperamento e personalidade"),
    ("vinculo", "Vínculo e apego"),
]

SLIDERS = [
    dict(slug="orientacao-sexual", group="orientacao", name="Orientação sexual", poles=("hétero", "homo"),
         pos=["hétero", "hétero-bi", "bi", "homo-bi", "homo"], presumed=0,
         extra=("pan", "Pansexual: o gênero não é critério para mim"),
         measures="Para que lado a sua atração sexual aponta.",
         pos_text=["Atração sexual só por outro gênero.", "Quase sempre por outro gênero; às vezes pelo mesmo.", "Pelos dois, sem um pesar muito mais.",
                   "Quase sempre pelo mesmo gênero; às vezes por outro.", "Atração sexual só pelo mesmo gênero."],
         why0="A sociedade presume heterossexualidade até prova em contrário; é o que ninguém precisa anunciar.",
         not_="Não mede orientação romântica (régua separada) nem identidade de gênero. Pan e omni não são um ponto da régua: a régua mede para que lado, e pan diz que gênero não é critério. Por isso é uma marcação à parte, que costuma acompanhar o centro, mas pode acompanhar qualquer posição.",
         links="Define quais subpropriedades de Atração existem para você."),
    dict(slug="orientacao-romantica", group="orientacao", name="Orientação romântica", poles=("romântico", "arromântico"),
         pos=["romântico", "quase sempre", "às vezes", "raramente", "arromântico"], presumed=0,
         measures="Quanto você sente atração romântica (a vontade de vínculo amoroso), separada da sexual.",
         pos_text=["Sinto atração romântica com facilidade.", "Sinto, mas não por qualquer pessoa.", "Às vezes sinto, às vezes não.",
                   "Raramente sinto.", "Não sinto atração romântica; posso amar de outras formas."],
         why0="A sociedade presume que todo mundo quer um romance.",
         not_="Não mede capacidade de amar: pessoas arromânticas amam amigos, família, animais. Não mede libido.",
         links="Explica 'desejo mas não amo' e 'amo mas não desejo' sem patologizar. Liga à Paixão e ao Compromisso."),
    dict(slug="largura-atracao", group="orientacao", name="Largura da atração", poles=("estreita", "diversificada"),
         pos=["um tipo só", "poucos tipos", "alguns tipos", "muitos tipos", "qualquer tipo"], presumed=0,
         measures="Quão aberto é o conjunto de traços que te atrai.",
         pos_text=["Tenho um tipo muito definido.", "Tenho poucos tipos.", "Alguns tipos, com variação.", "Muitos tipos diferentes me atraem.", "Quase qualquer tipo pode me atrair; depende da pessoa."],
         why0="Presumido por dedução: a sociedade espera que você tenha 'um tipo', dentro do padrão de beleza.",
         not_="Não mede intensidade da atração nem libido.",
         links="Liga à subpropriedade física da Atração e à Compatibilidade."),
    dict(slug="identidade-genero", group="identidade", name="Identidade de gênero", poles=("cis", "trans"),
         pos=["cis", "mais cis que não-binário", "não-binário", "mais trans que não-binário", "trans"], presumed=0, fluid=True,
         measures="Onde você se coloca entre o gênero que lhe foi designado e outro.",
         pos_text=["Me identifico com o gênero designado ao nascer.", "Mais perto do designado, com alguma distância.", "Não-binário: fora dos dois, ou entre eles.",
                   "Mais perto de outro gênero, com alguma distância.", "Me identifico com um gênero diferente do designado."],
         why0="A sociedade presume que todo mundo é cis.",
         not_="Não mede orientação (para quem você sente atração) nem expressão (como você se apresenta). Fluidez é o controle de variabilidade: se a sua posição se move, marque quanto.",
         links="Só mede onde você se coloca. Nenhuma propriedade depende dela."),
    dict(slug="papel-genero", group="identidade", name="Papel de gênero", poles=("hipermasculino", "hiperfeminino"),
         pos=["hipermasculino", "masculino", "neutro", "feminino", "hiperfeminino"], presumed=None,
         measures="Que lugar você ocupa no roteiro que a sociedade atribui a cada gênero dentro do vínculo: quem provê, quem cuida, quem toma a iniciativa, quem cede, quem protege, quem se emociona.",
         pos_text=["Ocupo o roteiro masculino com força: provejo, protejo, inicio, não me emociono.", "Mais para o roteiro masculino.", "No meio, ou fora do roteiro.",
                   "Mais para o roteiro feminino.", "Ocupo o roteiro feminino com força: cuido, cedo, me emociono, sou protegida."],
         why0="O presumido depende do seu gênero: a sociedade espera o polo masculino de homens e o feminino de mulheres. A régua marca os dois; você sabe qual é o seu.",
         not_="Não mede aparência (roupa, voz, gesto): é papel, não expressão.",
         links="Infla ou rebaixa Suporte, Proteção e Abertura sentimental conforme você segue ou recusa o roteiro."),
    dict(slug="libido", group="sexualidade", name="Libido", poles=("muito alta", "muito baixa"),
         pos=["muito alta", "alta", "média", "baixa", "muito baixa"], presumed=2,
         measures="Quanto desejo sexual você sente, em geral.",
         pos_text=["Desejo muito frequente e intenso; ocupa espaço na vida.", "Desejo frequente.", "Desejo moderado.", "Desejo pouco frequente.", "Pouco ou nenhum desejo sexual."],
         why0="Presumido ao centro: a sociedade espera um desejo 'moderado' e estigmatiza os dois extremos.",
         not_="Não mede abertura a práticas (régua separada) nem orientação. Libido varia com o tempo, com a saúde e com a fase; não é defeito.",
         links="Liga à Atração sexual e à Compatibilidade íntima."),
    dict(slug="abertura-sexual", group="sexualidade", name="Abertura sexual", poles=("não fetichista", "fetichista"),
         pos=["baunilha", "pouca", "alguma", "bastante", "muita"], presumed=0,
         measures="Quanta abertura você tem a práticas fora do roteiro sexual comum.",
         pos_text=["Prefiro o roteiro comum.", "Pouca abertura; algo de vez em quando.", "Alguma abertura.", "Bastante abertura; gosto de explorar.", "Muita abertura; o fora do roteiro é o meu roteiro."],
         why0="A sociedade presume o 'baunilha' e trata o resto como exceção.",
         not_="Não mede libido nem a quantidade de fetiches (régua separada). Kink consensual é comum e não é capítulo à parte da pessoa.",
         links="Subpropriedade de Atração; pesa na Compatibilidade íntima."),
    dict(slug="especificidade-fetiches", group="sexualidade", name="Especificidade dos fetiches", poles=("poucos e específicos", "muitos e variados"),
         pos=["nenhum", "um ou dois", "alguns", "vários", "muitos"], presumed=0,
         measures="A largura do seu repertório: quantos interesses específicos você tem, separado da intensidade.",
         pos_text=["Nenhum interesse específico.", "Um ou dois bem definidos.", "Alguns.", "Vários, variados.", "Muitos; o repertório é amplo."],
         why0="A sociedade presume nenhum.",
         not_="Não mede o quanto você pratica, só o quanto há no repertório.",
         links="Pesa na Compatibilidade íntima e no que conta como novidade íntima."),
    dict(slug="sociabilidade", group="base", name="Sociabilidade", poles=("extrovertido", "introvertido"),
         pos=["preciso de gente por perto", "sociável", "no meio", "seletivo", "preciso ficar só"], presumed=0,
         measures="Quanto o contato social te recarrega ou te esgota.",
         pos_text=["Gente me recarrega; sozinho eu murcho.", "Gosto de gente; fico bem em grupo.", "Depende do dia e das pessoas.", "Prefiro poucas pessoas, escolhidas.", "Gente me esgota; preciso de silêncio para recarregar."],
         why0="A sociedade presume o sociável.",
         not_="Não mede timidez nem gosto por sair (régua separada). Introvertido não é tímido.",
         links="Prevê Compatibilidade de ritmo e quanto tempo você quer com o outro versus com os outros."),
    dict(slug="sair", group="base", name="Gosto por sair", poles=("gosta de sair", "prefere ficar em casa"),
         pos=["saio sempre que posso", "gosto de sair", "no meio", "prefiro ficar", "quase não saio"], presumed=0,
         measures="Quanto você gosta de sair de casa: bares, festas, passeios, rua.",
         pos_text=["Saio sempre que posso.", "Gosto de sair.", "Tanto faz; depende.", "Prefiro ficar em casa.", "Quase não saio; casa é meu lugar."],
         why0="O roteiro do namoro presume que se gosta de sair.",
         not_="Não é sociabilidade: dá para ser introvertido e adorar sair, ou sociável e caseiro. Esta régua costuma variar muito por fase: marque a variabilidade.",
         links="Uma lacuna que pode aparecer no Teste de Casal."),
    dict(slug="viajar", group="base", name="Viajar", poles=("gosta de viajar", "prefere ficar"),
         pos=["viajo sempre que posso", "gosto de viajar", "no meio", "prefiro ficar", "quase não viajo"], presumed=0,
         measures="Quanto você gosta de viajar.",
         pos_text=["Viajo sempre que posso.", "Gosto de viajar.", "Tanto faz.", "Prefiro ficar.", "Quase não viajo."],
         why0="A sociedade presume que se gosta de viajar.",
         not_="Não é gostar de sair: há quem saia toda noite e odeie viajar, e o contrário. O tipo de viagem fica nos Gostos.",
         links="Compatibilidade de estilo de vida e de projeto."),
    dict(slug="novidade", group="base", name="Busca de novidade", poles=("mantém o que já gosta", "busca coisas novas"),
         pos=["rotina", "mais rotina", "no meio", "mais novidade", "sempre novidade"], presumed=2,
         measures="Quanto você prefere o que já conhece ou o que ainda não experimentou.",
         pos_text=["Gosto do que já gosto; novidade cansa.", "Mais rotina do que novidade.", "Um pouco de cada.", "Mais novidade do que rotina.", "Preciso de coisas novas o tempo todo."],
         why0="Presumido ao centro: a sociedade não cobra um dos lados.",
         not_="Não mede coragem nem abertura emocional. É a abertura à experiência do Big Five.",
         links="Quem busca novidade sofre mais com a Monotonia e precisa mais do que sustenta a Paixão. Duas pessoas distantes nesta régua leem a mesma relação como 'chata' e 'segura'."),
    dict(slug="estrutura", group="vinculo", name="Estrutura", poles=("monogâmico", "não monogâmico"),
         pos=["monogâmico", "quase sempre", "depende", "quase nunca", "não monogâmico"], presumed=0,
         measures="Que estrutura de vínculo você quer: exclusiva ou não.",
         pos_text=["Quero exclusividade.", "Quase sempre quero exclusividade.", "Depende da relação e da fase.", "Quase nunca quero exclusividade.", "Não quero exclusividade; não-monogamia é o meu modelo."],
         why0="A sociedade presume a monogamia.",
         not_="Não mede ciúme (traço) nem fidelidade: pessoas não monogâmicas têm acordos e os cumprem.",
         links="Muda a leitura de Posse e de Exclusividade acordada."),
    dict(slug="apego", group="vinculo", name="Intensidade do apego", poles=("pouco apegado", "muito apegado"),
         pos=["desapegado", "pouco", "no meio", "bastante", "muito apegado"], presumed=2,
         measures="Quanto você se apega quando gosta de alguém.",
         pos_text=["Gosto sem me prender.", "Me apego pouco.", "Me apego na medida.", "Me apego bastante.", "Me apego muito, e rápido."],
         why0="Presumido ao centro: a sociedade cobra 'nem grudento nem frio'.",
         not_="Não é Posse nem Dependência: essas são valores de um vínculo (o que você sente por esta pessoa); apego é traço seu. O traço prevê os valores, e a constelação confere.",
         links="Apego alto costuma andar com Posse e Dependência altas nos retratos. Se não andar, o que você faz é diferente do que acha que é."),
    dict(slug="carencia", group="vinculo", name="Carência", poles=("autossuficiente", "carente"),
         pos=["autossuficiente", "pouco", "moderado", "bastante", "carente"], presumed=0,
         measures="Quanto você precisa ser cuidado por alguém para se sentir bem.",
         pos_text=["Fico bem sozinho e não sinto falta de cuidado.", "Gosto de cuidado, mas vivo bem sem.", "Sinto falta quando passa muito tempo.", "Procuro cuidado com frequência e fico mal sem.", "Aceito quase qualquer vínculo para não ficar sem cuidado."],
         why0="A sociedade presume que o adulto não precisa de ninguém. É um presumido falso, todo mundo precisa, mas é o que ela cobra.",
         not_="Não é solidão (falta de contato): dá para estar cercado de gente e carente.",
         links="Infla Dependência, Paixão e Investimento nos seus retratos e rebaixa a exigência; anda junto com apego ansioso."),
    dict(slug="abertura-sentimental", group="vinculo", name="Abertura sentimental", poles=("expressivo", "reservado"),
         pos=["digo tudo", "digo quase tudo", "no meio", "guardo quase tudo", "guardo tudo"], presumed=None,
         measures="Quanto do que você sente você mostra; quanto esconde.",
         pos_text=["Digo o que sinto assim que sinto.", "Digo quase tudo.", "Depende de para quem e de quando.", "Guardo quase tudo.", "Guardo tudo; quase ninguém sabe o que sinto."],
         why0="O presumido depende de gênero e cultura: de homens se espera o reservado; de mulheres, o expressivo.",
         not_="Não mede intimidade (o que já se conhece) nem receptividade (régua separada). É a saída do canal.",
         links="A lacuna do Teste de Casal entre o que eu sinto e o que você acha que eu sinto nasce aqui."),
    dict(slug="receptividade", group="vinculo", name="Receptividade sentimental", poles=("receptivo", "fechado"),
         pos=["recebo tudo", "recebo quase tudo", "no meio", "recebo pouco", "não recebo"], presumed=0,
         measures="Quanto você está disposto a receber o que o outro sente: escutar, aceitar afeto, aceitar crítica, deixar que te mude.",
         pos_text=["Ouço e aceito o que me trazem.", "Quase sempre.", "Depende do que é e de quem traz.", "Recebo pouco; me defendo.", "Não recebo; fecho, corrijo ou minimizo."],
         why0="A sociedade presume que todo mundo sabe ouvir.",
         not_="Não é concordar: receber é registrar o que o outro sente, mesmo discordando.",
         links="A lacuna do Teste de Casal entre o que você diz e o que eu registro nasce aqui."),
    dict(slug="vinculo-publico", group="vinculo", name="Vínculo em público", poles=("discreto", "exibido"),
         pos=["escondo", "reservado", "assumo sem exibir", "mostro", "exibo"], presumed=2,
         measures="Quanto você quer mostrar que está com alguém.",
         pos_text=["Escondo; quase ninguém sabe.", "Sou reservado; quem precisa sabe.", "Assumo sem exibir.", "Mostro; gosto que vejam.", "Exibo; faz parte de quem eu sou."],
         why0="Presumido ao centro: 'assumir sem exibir'. Esconder é lido como vergonha ou traição; exibir, como insegurança.",
         not_="Não mede amor nem compromisso. O motivo muda tudo: mostrar por capital social, por prova, por pertencimento, por afirmação ou por orgulho; esconder por vergonha, por segurança, por compromisso baixo, por outra relação ou por traço. Em casais fora da norma, discreto pode ser risco real, não vergonha.",
         links="Uma lacuna que pode aparecer no Teste de Casal: um quer postar, o outro não."),
]
assert len(SLIDERS) == 18

TASTES = [
    ("viagem", "Tipo de viagem", ["praia", "cidade", "natureza", "aventura", "lenta", "cultural", "gastronômica", "mochilão", "resort", "estrada"]),
    ("comida", "Comida", ["caseira", "de rua", "restaurante", "vegetal", "churrasco", "japonesa", "italiana", "picante", "doce", "experimentar de tudo"]),
    ("cultura", "Cultura", ["livros", "teatro", "museus", "shows", "cinema", "história", "ciência", "política", "esporte", "jogos"]),
    ("filme", "Filme e série", ["drama", "comédia", "terror", "ficção científica", "documentário", "romance", "ação", "animação", "suspense", "novela"]),
    ("musica", "Música", ["MPB", "rock", "pop", "sertanejo", "samba e pagode", "funk", "eletrônica", "hip-hop", "jazz", "clássica", "indie", "folk", "rap", "reggae", "metal", "gospel", "forró", "axé", "reggaeton", "brega"]),
    ("lazer", "Lazer", ["esporte", "academia", "trilha", "praia", "bar", "festa", "casa", "cozinhar", "jogar", "dormir"]),
]

# ---------------------------------------------------------------------------
# Textos das páginas
# ---------------------------------------------------------------------------
HOME = dict(
    kicker="A teoria do amor",
    title="Olhe para quem você mantém por perto.",
    title2="É você que está ali.",
    lead="Dizemos quem somos pelas pessoas que mantemos por perto. Cada uma está ali porque alguma coisa em nós é alimentada por ela, e quase nunca sabemos nomear o quê. The Love Theory abre a palavra 'amor' em partes, mede cada parte, e devolve um retrato do que você sente por alguém hoje.",
    thesis=[
        ("Decompor", "O que se sente por alguém, em dezoito propriedades nomeáveis: admiração, afeto, atração, confiança, posse, abertura, liberdade, e as outras."),
        ("Medir", "Cada propriedade naquele momento, com um valor de 0 a 10. O resultado é um retrato datado, nunca um veredito."),
        ("Olhar o conjunto", "Depois de vários retratos, o que se repete em quem você mantém perto é um retrato de você."),
        ("Apontar para dentro", "A mesma régua para o amor-próprio, para o casal e para quem você é no amor."),
    ],
    independence_title="Amamos e admiramos de formas diferentes",
    independence=("Dá para amar alguém sem admirar. Dá para admirar o caráter de uma pessoa e não a competência, ou o talento e não os valores. "
                  "Dá para confiar sem atração, sentir atração sem confiar, investir muito em quem retribui pouco. "
                  "Nenhuma dessas combinações é errada: cada uma é um jeito de amar, e quase ninguém sabe nomear o seu. "
                  "As propriedades são independentes, e o site nunca soma os valores num total."),
    privacy="Nada do que você responde sai do seu aparelho. Não há conta, não há servidor, não há envio.",
)

MODEL_PAGE = dict(
    title="O modelo: propriedade e valor",
    lead="Propriedade é aquilo que se sente. Valor é a medida do que se sente, naquele momento. O resto do site é consequência disso.",
    terms=[
        ("Propriedade", "Aquilo que se sente. Uma dimensão do vínculo.", "Confiança"),
        ("Subpropriedade", "Um componente nomeável da propriedade.", "Confiança: lealdade, honestidade, previsibilidade"),
        ("Item", "A pergunta concreta que mede uma subpropriedade.", "'Se ela soubesse um segredo meu, eu dormiria tranquilo.'"),
        ("Valor", "A medida do que se sente, de 0 a 10, naquele momento.", "Confiança = 8"),
        ("Variabilidade", "Quanto o valor oscila. Alguns valores são fixos; outros mudam de semana para semana.", "Vontade de sair: alta em algumas fases, zero em outras"),
        ("Retrato", "Um perfil datado. O teste sempre gera um retrato, nunca uma verdade.", "'Ana, 27 de novembro de 2026'"),
        ("Tipo de amor", "Uma região do espaço de retratos. Um padrão reconhecível.", "Amizade: Afeto, Confiança e Abertura altos; Atração e Posse baixas"),
        ("Modulador", "O que, em quem sente, deforma o valor.", "Trauma de abandono eleva Posse"),
        ("Sombra", "Propriedade de sinal negativo que também compõe o vínculo.", "Mágoa, rivalidade, medo"),
        ("Raiz", "De onde o valor vem. O mesmo valor pode ter raízes diferentes.", "Posse 7 por medo de perder; Posse 7 por sentir-se dono"),
        ("Traço de expressão", "Como o valor aparece para fora.", "Agressivo: proíbe. Pacífico: cala e guarda mágoa"),
        ("Heurística", "O atalho que usamos para prever se vai dar certo: red flag, green flag.", "'Fala mal de todos os ex'"),
    ],
    rules=[
        ("Tudo é mutável.", "O valor é a percepção daquele momento. Por isso o retrato é datado, e por isso vale refazer depois: três meses, um ano."),
        ("As propriedades são independentes.", "Cada uma é um eixo próprio; o valor de uma não puxa o de outra. Admiração 9 com Afeto 2 e Afeto 9 com Admiração 2 são dois amores diferentes, não um certo e um errado. O site nunca soma os valores num total."),
        ("Zero é um valor legítimo.", "Amizade tem Atração 0 e continua sendo amor. Não existe 'amor completo' como meta."),
        ("Todo valor tem uma variabilidade.", "Há quem esteja sempre no mesmo ponto; há quem oscile. A palavra é variabilidade, não inconsistência: inconsistência julga, variabilidade descreve."),
        ("Sombras entram na conta.", "Um perfil sem sombras é cartão de felicitação, não retrato."),
        ("Valor e peso.", "Na escala profunda, além de quanto você sente, há quanto isso importa para você. A diferença entre os dois é um dos resultados mais reveladores: 'você sente pouca admiração e isso te importa muito' é um diagnóstico em uma linha."),
    ],
    sources_title="De onde vem a imagem",
    sources_lead="O valor que você marca não nasce só do que sente; nasce da imagem que fez da pessoa, e essa imagem tem fontes com confiabilidades diferentes.",
    sources=[
        ("Percepção direta", "O que você viu e viveu com ela. A fonte principal e a mais lenta de formar."),
        ("Expectativa", "O que você esperava sentir ou encontrar antes de conhecer. Expectativa alta é a matéria-prima da idealização."),
        ("Descobertas positivas", "O que subiu o valor com o tempo: 'não esperava que fosse tão leal'."),
        ("Descobertas negativas", "O que baixou: 'descobri que mente'."),
        ("Reputação", "O que dizem dela. Pesa em Confiança e Admiração antes de qualquer prova; é a maior fonte de flags emprestadas."),
        ("Aprovação do círculo", "O que dizem de vocês dois. Prevê duração melhor do que o senso comum admite: o 'efeito Romeu e Julieta' não se confirmou; a aprovação da rede prevê estabilidade."),
    ],
    sources_end="Um valor alto feito só de expectativa e reputação é um valor emprestado; um valor alto feito de percepção e descobertas é um valor próprio. A escala profunda pergunta, em cada família, se a pessoa foi melhor ou pior do que você esperava.",
)

TIME_PAGE = dict(
    title="O que o tempo faz",
    lead="O tempo não é só uma propriedade; é uma força que age sobre todas as outras, e age mais forte sobre a Paixão. É a parte do amor que mais gente confunde com 'acabou'.",
    does_title="O que o tempo faz, em média",
    does=[
        ("Paixão cai.", "A intensidade obsessiva do começo tende a cair. As estimativas variam: para a limerência, costuma-se citar de 18 meses a 3 anos. É média, não regra: uma revisão de 25 estudos mostrou que o amor romântico sem a obsessão pode durar em relações longas."),
        ("Afeto, Intimidade, Confiança e Compromisso podem crescer,", "se o vínculo sobrevive à queda e é cuidado. É a passagem do amor apaixonado para o amor companheiro, e ela não é automática: um estudo mostrou que o tempo desgastou os dois."),
        ("A vontade de estar junto é uma soma:", "Paixão, Afeto (conforto) e Compatibilidade de convívio. A monotonia corrói as três de jeitos diferentes: tira a novidade da Paixão, transforma o conforto em tédio e reduz o convívio à logística: contas, filhos, agenda."),
        ("Posse e Dependência podem subir", "por hábito mesmo com a Paixão em queda: é o ficar junto por inércia."),
    ],
    keeps_title="O que sustenta ou reacende",
    keeps=[
        ("Novidade compartilhada.", "Fazer coisas novas juntos. Num experimento de 1993, 53 casais foram acompanhados por 10 semanas: os que fizeram atividades estimulantes terminaram mais satisfeitos do que os que fizeram atividades só agradáveis. Em estudos de laboratório de 2000, uma tarefa nova e estimulante melhorou a visão que os casais tinham da relação. Ser agradável não basta: a atividade precisa estimular."),
        ("Criatividade e brincadeira.", "Humor, jogo, surpresa. Inventar rituais em vez de só repetir os que existem."),
        ("Diversificar.", "Lugares, assuntos, pessoas, papéis. Aprender algo juntos, viajar, mudar o cenário, trocar quem decide."),
        ("Autonomia que alimenta o desejo.", "O desejo precisa de distância, mistério e de ver o outro no próprio mundo, brilhando longe de você (Perel). Fusão total pode desgastar a Paixão; vidas separadas que se encontram podem mantê-la."),
        ("Rituais de reconexão.", "Pequenos pedidos de atenção atendidos, rituais diários, conversa que não é logística (Gottman)."),
        ("Novidade íntima.", "Curiosidade sexual, repertório, falar sobre desejo."),
        ("O que não funciona:", "a intermitência. Sumir e voltar reacende a Paixão por ansiedade, não por desejo; pode viciar e corroer a Confiança. É a versão tóxica da novidade."),
    ],
)

SEXUALITY_PAGE = dict(
    title="Tipos de sexualidade e atração",
    lead="É o modulador mais visível e o mais mal explicado. O escopo aqui é o que afeta como se ama, não um guia de identidade.",
    items=[
        ("Orientação sexual", "Hetero, homo, bi, pan, assexual (um espectro: gray-A, demissexual) e outras. Define para quem a atração sexual aponta."),
        ("Orientação romântica, distinta da sexual", "Arromântico, birromântico e outras. Explica 'amo mas não desejo' e 'desejo mas não amo' sem patologizar."),
        ("Tipos de atração", "Sexual, romântica, sensual, estética, platônica, intelectual. São as subpropriedades da família Atração."),
        ("Identidade de gênero", "Fora do escopo como guia: orientação não é identidade. A régua da Autodescoberta só mede onde a pessoa se coloca."),
        ("Papel de gênero", "O roteiro que a sociedade atribui a cada gênero dentro do vínculo: quem provê, cuida, inicia, cede, protege. Modula Suporte, Proteção e Abertura sentimental."),
        ("Libido e intensidade", "Variam entre pessoas e no tempo. Não é defeito."),
        ("Kink, fetiche, preferências", "Consensual, comum, subpropriedade de Atração, e não um capítulo à parte da pessoa."),
        ("Desejo por alguém da família de sangue", "É tabu em quase toda cultura, e mesmo assim aparece em fantasias de muita gente adulta. Sentir ou imaginar não é fazer, e não define quem você é. O que muda tudo é o ato: com menor de idade é abuso, sempre; entre adultos, a autoridade, a dependência e o medo de perder a família podem tirar a liberdade de dizer não. A lei também varia. No Brasil, primos podem se casar, e pais, filhos e irmãos não; em alguns países, sexo entre irmãos adultos é crime. O casamento entre primos é comum em partes do mundo, como em muitos países árabes. Filhos de parentes próximos têm risco maior de doenças genéticas. Se alguém da família pressionou ou forçou você, a culpa não é sua: os canais de ajuda estão no aviso completo, na página Sobre."),
        ("Monogamia como orientação ou como escolha", "Debate aberto. O site apresenta os dois lados e não decide por você."),
        ("Os três sistemas de Fisher", "Na hipótese de Fisher, desejo, atração romântica e apego podem rodar separados, em pessoas diferentes ao mesmo tempo. Isso ajudaria a explicar parte da confusão que o Teste de Casal pode revelar."),
    ],
)

TYPES_INTRO = ("Um tipo é uma região do espaço de retratos: um padrão reconhecível de propriedades altas e baixas. "
               "O site mostra cada tipo com seu perfil-padrão para você comparar com o retrato que gerou. "
               "Nenhum tipo é meta; o 'amor consumado' de Sternberg, com tudo alto, pode ser difícil de manter.")

TYPES_BY_RELATION = [
    ("Romântico", "O que o senso comum chama de amor. Qualquer combinação de propriedades pode estar aqui."),
    ("Amizade", "Aristóteles separou três: por utilidade, por prazer, por virtude. Mapeiam em Suporte, Compatibilidade e Admiração."),
    ("Família", "Parental, filial, fraternal, escolhida. Storge: Afeto, Compromisso e tempo longo, muitas vezes sem admiração e sem escolha."),
    ("Fã e parassocial", "Admiração, Paixão e Investimento altos, Reciprocidade zero, intimidade imaginada. A escala de McCutcheon tem três níveis: entretenimento, intenso-pessoal, limítrofe."),
    ("Platônico e queerplatônico", "Intimidade e Compromisso altos sem atração romântica nem sexual."),
    ("Mentor e aprendiz", "Admiração alta com Suporte e Confiança."),
    ("Colegas e sócios", "Confiança e Compatibilidade de projeto, com Afeto variável."),
    ("Ex", "Amor residual: tempo e nostalgia altos, Compromisso zero, sombras no meio."),
    ("Animal de companhia", "Afeto, Suporte e Confiança altíssimos, Atração zero, Abertura unilateral. Amor pleno pelo modelo, e a prova de que o modelo não depende de reciprocidade verbal."),
]

TYPES_BY_STRUCTURE = [
    ("Monogamia", "Exclusividade acordada e, em geral, desejada."),
    ("Não-monogamia ética, relacionamento aberto, poliamor, anarquia relacional", "Leitura diferente de Posse e de Exclusividade acordada. A compersão (alegrar-se com a alegria do parceiro com outro) é o inverso do ciúme."),
    ("Situationship, amizade colorida", "Compromisso indefinido por escolha. O Teste de Casal mostra que a camada do 'suposto' costuma divergir."),
]

TYPES_BY_PHASE = "Paixão ou limerência, lua de mel, companheirismo, longa duração, declínio, retomada, luto."

ABOUT = dict(
    title="Sobre",
    text=[
        "The Love Theory é um mapa de como amamos. Parte de uma ideia simples: 'amor' é uma palavra só para uma mistura de coisas diferentes, e cada pessoa mistura de um jeito.",
        "O site não é diagnóstico, não é terapia e não substitui conversa. Os testes são um começo de conversa, consigo mesmo e com o outro; nunca um veredito.",
        "As teorias de referência estão citadas na página de teorias. Onde a evidência é fraca ou contestada, o site diz.",
        "Por onde começar: a Escala do Amor para uma pessoa de cada vez; a Autodescoberta para você; o Teste de Casal, os Limites e o Manter a Chama a dois; as duas listas Antes de Partir, a do amor e a do sexo, para o que você quer viver; a Mitologia Sexual para testar o que você sabe sobre sexo; o Ficar ou ir? quando a dúvida é essa. Refaça depois de alguns meses: a comparação no tempo é parte do método.",
    ],
    privacy_title="Privacidade",
    privacy=[
        "Nada do que você responde sai do seu aparelho. Não há conta, não há servidor que receba respostas, não há envio.",
        "Os retratos, o mapa de si e as respostas do Teste de Casal ficam guardados no armazenamento local do seu navegador. Limpar os dados do navegador apaga tudo.",
        "No Teste de Casal, nos Limites, no Manter a Chama e nas listas Antes de Partir, as respostas viajam dentro do link que você manda para a outra pessoa. Quem tem o link tem as respostas; mande só para quem deve ver.",
        "O site usa a Cloudflare Web Analytics, que conta visitas sem cookies e sem identificar pessoas.",
    ],
)

# ---------------------------------------------------------------------------
# Ficar ou ir? (Stay or Go): a sexta ferramenta
# ---------------------------------------------------------------------------
STAY = dict(
    name="Ficar ou ir?", en="Stay or Go",
    kicker="Ficar ou ir?",
    title="Devo ficar com essa pessoa?",
    lead=("Um teste para pesar, não para decidir por você. Primeiro as linhas vermelhas, que não entram na balança. "
          "Depois o que pesa a favor e o que pesa contra, cada item com a sua nota. No fim, uma tabela em que você "
          "ajusta quanto cada coisa pesa para você, e as razões pelas quais fica, separadas entre razões de amor e razões de prisão."),
    relations=[("parceiro", "Romance"), ("amigo", "Amizade"), ("familia", "Família"), ("outro", "Outro")],
    levels=["Nunca", "Uma vez", "Às vezes", "Com frequência"],
    # red: nível a partir do qual é linha vermelha (1 = já na primeira vez); grave: nível que pede reparação séria;
    # help: mostra os canais de ajuda em qualquer nível; safety: no nível vermelho, some a balança e nada é salvo
    redlines=[
        dict(id="violencia", label="Violência física", q="Bateu, empurrou, segurou à força, quebrou coisas para intimidar.", red=1, help=True, safety=True),
        dict(id="ameaca", label="Ameaças e intimidação", q="Ameaçou machucar você, se machucar se você sair, ou expor você.", red=1, help=True, safety=True),
        dict(id="coercao", label="Coerção sexual", q="Pressionou, insistiu depois do não, tratou sexo como obrigação.", red=1, help=True, safety=True),
        dict(id="traicao", label="Traição", q="Quebrou o acordo de exclusividade ou de confiança que vocês tinham. O que conta como traição é o acordo de vocês, não o dos outros.", red=2, grave=1),
        dict(id="mentira", label="Mentiras compulsivas", q="Mente sobre coisas pequenas e grandes, mesmo sem precisar, e sustenta a mentira quando confrontada.", red=2),
        dict(id="manipulacao", label="Manipulação", q="Faz você duvidar da própria memória, usa chantagem emocional, usa a culpa como arma.", red=2, help=True),
        dict(id="controle", label="Controle", q="Controla dinheiro, celular, roupa, com quem você fala; afasta você de amigos e família.", red=1, help=True, safety=True),
        dict(id="humilhacao", label="Humilhação", q="Xinga, diminui, ridiculariza, inclusive na frente de outras pessoas.", red=2, help=True),
    ],
    red_text=("Linhas vermelhas não entram na balança. Traição, violência, mentira compulsiva, manipulação, controle e coerção não são "
              "contras a serem pesados contra prós: são razões por si. Um lado bom não compensa um lado que machuca."),
    help_text=("Se há violência, ameaça, coerção, controle, humilhação ou manipulação, isso não é um teste: é segurança. No Brasil, em perigo imediato, ligue para a Polícia no 190. A Central de Atendimento à Mulher atende pelo 180, 24 horas, também no WhatsApp (61) 9610-0180. O Disque 100 recebe denúncias de violações contra qualquer pessoa, e o CVV ouve qualquer pessoa pelo 188, 24 horas. Fale com alguém de confiança hoje. Se a pessoa tem acesso a este aparelho, use outro: buscas e ligações podem deixar registro."),
    early_text=["Em perigo imediato, a Polícia atende pelo 190 no Brasil. Em Portugal, a emergência é o 112.",
                "No Brasil, a Central de Atendimento à Mulher atende pelo 180, 24 horas, também no WhatsApp (61) 9610-0180. O Disque 100 recebe denúncias de violações contra qualquer pessoa, e o CVV ouve qualquer pessoa pelo 188, 24 horas. Em Portugal, a linha de apoio a vítimas de violência doméstica é o 800 202 148.",
                "Se a pessoa tem acesso a este aparelho, buscas e ligações podem deixar registro; outro aparelho é mais reservado.",
                "Você pode ir direto ao resultado agora ou, se preferir, continuar o teste. Com esta resposta marcada, nada é salvo."],
    once_text="Uma vez já merece atenção: observe se se repete e converse com alguém de confiança.",
    grave_text="Aconteceu uma vez. Não é automaticamente o fim, mas não é um contra comum: é uma quebra que só se resolve com reparação real, nomeada e aceita pelos dois.",
    pros=[
        dict(id="eu", q="Com essa pessoa, eu sou eu mesmo.", prop="liberdade"),
        dict(id="confio", q="Confio nela.", prop="confianca"),
        dict(id="seguro", q="Me sinto seguro com ela, emocional e fisicamente.", prop="confianca"),
        dict(id="reparo", q="Quando brigamos, a conversa volta e alguma coisa muda.", prop="abertura"),
        dict(id="leve", q="Rimos juntos; estar com ela é leve.", prop="compatibilidade"),
        dict(id="aparece", q="Quando preciso, ela aparece.", prop="suporte"),
        dict(id="admiro", q="Admiro quem ela é.", prop="admiracao"),
        dict(id="futuro", q="Queremos o mesmo futuro.", prop="compromisso"),
        dict(id="afeto", q="Sinto carinho e desejo por ela.", q_amigo="Sinto carinho de verdade por ela.", prop="afeto"),
        dict(id="cresci", q="Cresci desde que ela está na minha vida.", prop="admiracao"),
        dict(id="circulo", q="As pessoas que me querem bem aprovam essa relação.", prop="compatibilidade"),
        dict(id="ouve", q="Ela me ouve de verdade.", prop="abertura"),
    ],
    cons=[
        dict(id="brigas", q="Brigamos sempre pelas mesmas coisas, e nada muda.", prop="abertura"),
        dict(id="desprezo", q="Há desprezo: olhos revirados, deboche, diminuição.", prop="sombras"),
        dict(id="preso", q="Me sinto preso.", prop="liberdade"),
        dict(id="monotonia", q="Caímos na monotonia e isso me corrói.", prop="temporalidade"),
        dict(id="atracao", q="Não sinto mais atração por ela.", q_amigo="Não tenho mais vontade de estar com ela.", prop="atracao"),
        dict(id="semfuturo", q="Não vejo futuro: não há planos, ou os planos são só meus.", prop="temporalidade"),
        dict(id="corte", q="Divergimos em linhas de corte: filhos, lugar, religião, dinheiro, o que se come.", prop="compatibilidade"),
        dict(id="dou", q="Eu dou muito mais do que recebo.", prop="reciprocidade"),
        dict(id="magoa", q="Guardo mágoas que nunca foram reparadas.", prop="sombras"),
        dict(id="encolho", q="Preciso me encolher para não dar problema.", prop="liberdade"),
        dict(id="vida", q="Meus amigos e minha vida fora da relação encolheram.", prop="dependencia"),
        dict(id="falar", q="Não consigo falar com ela sobre o que sinto.", prop="abertura"),
        dict(id="medo", q="Tenho mais medo de sair do que vontade de ficar.", prop="dependencia"),
        dict(id="penso", q="Penso em sair com frequência.", prop="compromisso"),
    ],
    weights=[(1, "pesa pouco"), (2, "pesa"), (3, "pesa muito")],
    reasons=[
        dict(id="amor", label="Amor", kind="amor"),
        dict(id="historia", label="Carinho e história", kind="amor"),
        dict(id="crescemos", label="Crescemos juntos", kind="amor"),
        dict(id="filhos", label="Filhos", kind="responsabilidade"),
        dict(id="habito", label="Hábito", kind="prisao"),
        dict(id="so", label="Medo de ficar só", kind="prisao"),
        dict(id="dever", label="Dever ou culpa", kind="prisao"),
        dict(id="dinheiro", label="Dinheiro ou casa", kind="prisao"),
        dict(id="investi", label="Já investi demais para sair", kind="prisao"),
        dict(id="mude", label="Esperança de que mude", kind="prisao"),
        dict(id="dirao", label="Medo do que vão dizer", kind="prisao"),
        dict(id="quem", label="Não sei quem eu seria sem ela", kind="prisao"),
        dict(id="status", label="O que ela me dá de status", kind="prisao"),
    ],
    readings=dict(
        red="Antes de qualquer balança, há linhas vermelhas. O resto do resultado está abaixo, mas é isto que precisa ser olhado primeiro.",
        pros_amor="Os prós pesam mais, e as razões para ficar são de amor. O que pesa contra tem nome: {cons}. É sobre isso que vale conversar, e o Teste de Casal foi feito para essa conversa.",
        pros_amor_help="Os prós pesam mais, e as razões para ficar são de amor. O que pesa contra tem nome: {cons}. Antes de conversar sobre isso a dois, fale com alguém de confiança sobre a linha vermelha que você marcou.",
        pros_amor_clean_help="Os prós pesam mais, as razões para ficar são de amor, e nada pesa muito contra. Mesmo assim, os prós não compensam a linha vermelha que você marcou: converse sobre ela com alguém de confiança.",
        red_safety="Você marcou pelo menos uma linha vermelha que pede segurança. Por isso este resultado não tem balança, porcentagens nem pesos.",
        pros_amor_clean="Os prós pesam mais, as razões para ficar são de amor, e nada pesa muito contra. Guarde este retrato e refaça daqui a um mês: se ele se repetir, é um padrão bom.",
        pros_prisao="Os prós pesam mais na balança, mas as razões que você marcou para ficar são de prisão: {reasons}. Vale perguntar se você fica pelo que a relação é ou pelo que custaria sair.",
        red_help="Você marcou violência, ameaça, coerção ou controle. A balança não responde a isso, e um teste a dois também não. Consertar isso não cabe a você. Procure ajuda primeiro, num aparelho a que a pessoa não tem acesso.",
        cons_amor="Os contras pesam mais, mas as razões para ficar são de amor. Isso é o retrato de uma relação em crise, não de uma relação acabada: o que mais pesa contra é {cons}, e tem conserto quando os dois querem.",
        cons_prisao="Os contras pesam mais e as razões para ficar são de prisão: {reasons}. Esse é o quadro mais difícil de sair e o que mais merece uma conversa com alguém de fora.",
        even="A balança está equilibrada. Nesses casos, o que decide costuma ser o que você marcou como razão para ficar: {all}.",
        even_none="A balança está equilibrada: sozinha, ela não aponta para nenhum dos lados.",
        pros_neutral="Os prós pesam mais. O que pesa contra tem nome: {cons}. É sobre isso que vale conversar, e o Teste de Casal foi feito para essa conversa.",
        pros_neutral_help="Os prós pesam mais. O que pesa contra tem nome: {cons}. Antes de conversar sobre isso a dois, fale com alguém de confiança sobre a linha vermelha que você marcou.",
        pros_neutral_clean="Os prós pesam mais, e nada pesa muito contra. Guarde este retrato e refaça daqui a um mês: se ele se repetir, é um padrão bom.",
        pros_neutral_clean_help="Os prós pesam mais, e nada pesa muito contra. Mesmo assim, os prós não compensam a linha vermelha que você marcou: converse sobre ela com alguém de confiança.",
        cons_neutral="Os contras pesam mais. O que mais pesa contra é {cons}. Vale olhar para isso com calma, de preferência com alguém de confiança.",
        none="Você não marcou nenhuma razão para ficar. Isso também é um dado.",
        responsibility="Você marcou filhos como razão. É uma razão legítima e não é razão de amor nem de prisão: é responsabilidade, e merece conversa própria.",
        footer="Isso não é um veredito; é o retrato de hoje. Refaça daqui a um mês. Se o retrato se repetir, ele passa a ser um padrão.",
    ),
)

# ---------------------------------------------------------------------------
# Meta do idioma, caminhos, navegação, textos de interface e das páginas
# ---------------------------------------------------------------------------
LANG_CODE = "pt"
OTHER_LANG = "en"
SWITCH_LABEL = "English"
PATHS = dict(home="index.html", theory="teoria.html", model="modelo.html", mechanisms="mecanismos.html", modulators="moduladores.html",
             time="tempo.html", flags="flags.html", types="tipos.html", sexuality="sexualidade.html", theories="teorias.html",
             scale="escala.html", couple="casal.html", selflove="amor-proprio.html", selfdiscover="autodescoberta.html",
             stay="ficar.html", portraits="retratos.html", about="sobre.html")
PROP_PREFIX = "propriedade-"
NAV = [("home", "Início"), ("theory", "Teoria"), ("scale", "Escala"), ("couple", "Teste de Casal"), ("selflove", "Autoamor"),
       ("selfdiscover", "Autodescoberta"), ("stay", "Ficar ou ir?"), ("portraits", "Meus retratos")]
TOOLS = [
    dict(key="theory", name="The Love Theory", kicker="A teoria", text="O conteúdo: o que forma um amor, de onde cada parte vem, o que o tempo faz, os tipos de amor e de atração, os atalhos que usamos."),
    dict(key="scale", name="Escala do Amor", kicker="Love Scale", text="O que eu sinto por esta pessoa, hoje. A mesma régua para amizade, romance, família e fã. Com vários retratos, a constelação mostra o que se repete."),
    dict(key="couple", name="Teste de Casal", kicker="Couple Test", text="O que cada um sente, acha que o outro sente, combinou e supõe ter combinado. E onde essas quatro camadas não batem."),
    dict(key="selflove", name="Autoamor", kicker="Self Love", text="A mesma régua apontada para mim. Sem confundir amor-próprio com narcisismo."),
    dict(key="selfdiscover", name="Autodescoberta", kicker="Self Discover", text="Quem eu sou como pessoa que ama e deseja, em réguas deslizantes, com a posição que a sociedade presume marcada em cada uma."),
    dict(key="stay", name="Ficar ou ir?", kicker="Stay or Go", text="Devo ficar com essa pessoa? Linhas vermelhas fora da balança; prós e contras com os pesos que você ajusta; as razões para ficar, de amor ou de prisão."),
]
SHORT = dict(atracao="Atração", paixao="Paixão", admiracao="Admiração", afeto="Afeto", intimidade="Intimidade", abertura="Abertura", compatibilidade="Compatib.",
             confianca="Confiança", suporte="Suporte", protecao="Proteção", investimento="Investim.", compromisso="Compromisso", posse="Posse",
             dependencia="Dependência", liberdade="Liberdade", temporalidade="Tempo", reciprocidade="Reciproc.", sombras="Sombras")
for _p in PROPS:
    _p.setdefault("key", _p["slug"]); _p["short"] = SHORT[_p["key"]]
for _s in SLIDERS:
    _s.setdefault("key", _s["slug"])

UI = dict(
    scale_name="Escala do Amor", selflove_name="Autoamor", selfdiscover_name="Autodescoberta",
    default_person="essa pessoa", radar_aria="Radar das 18 propriedades", nothing="Nada", totally="Totalmente", much="Muito", close="Fechar",
    share_title="Imagem para compartilhar", share_text="Sem nome de ninguém além do que você escreveu. Escolha o formato e baixe.",
    fmt=dict(post="Retrato 4:5", square="Quadrado 1:1", story="Story 9:16"), share_preview="Pré-visualização da imagem", download_png="Baixar PNG",
    share_btn="Baixar imagem para compartilhar",
    s_who="Quem é a pessoa?", nick_note="O nome fica só no seu aparelho. Pode ser um apelido.", name="Nome", name_ph="Ex.: Ana", relation="Que relação é esta?",
    version="Versão", quick_opt="Rápida", deep_opt="Profunda, com raiz, expectativa e peso",
    same_ruler="As propriedades são as mesmas para qualquer relação. É a mesma régua para a amizade e para o romance; o que muda é só o que você sente.",
    start="Começar", thermo_title="Antes: como você está agora?",
    thermo_text="O termômetro de disponibilidade. Ele não muda os valores; muda a leitura. Um retrato feito num momento fechado, ou num momento carente, se lê diferente.",
    continue_="Continuar", step_of="{i} de {n}", back="Voltar", next="Próxima", see_portrait="Ver o retrato", portrait="Retrato",
    result_title="O que você sente por {nome}, hoje", shadow_note="A área cinza é a camada de Sombras: ela não é uma ponta a mais, é o que escurece as outras.",
    closest_title="O tipo de amor mais próximo", closest="Mais próximo", second="Segundo", proximity="{p}% de proximidade",
    type_note="Um tipo é uma região; o seu retrato não precisa caber em nenhuma.", all_types="Todos os tipos.", combos_title="Combinações que merecem atenção",
    r_love_no_admire="Você ama sem admirar muito. É um jeito de amar, não um amor incompleto.",
    r_admire_no_attr="Admiração alta com Atração perto de zero: é o perfil de amizade, de mentor ou de fã, e é inteiro.",
    r_weight_gap="Valor abaixo do peso em {list}: você sente pouco disso e isso importa muito para você.",
    r_surprise="Descobertas positivas: {list} foram melhores do que você esperava.", r_disappoint="Descobertas negativas: {list} ficaram abaixo do esperado.",
    readings="Leituras", from_title="De onde vem",
    thermo_closed="Você fez este retrato num momento fechado para conexão (disponibilidade {a} de 10). Os valores baixos de Abertura, Confiança e Paixão podem ser o momento, não o vínculo.",
    thermo_needy="Você marcou carência alta. Carência responde sim a quase tudo: leia os valores altos com um desconto.",
    thermo_ok="Disponibilidade para conexão: {a} de 10. Nada que distorça muito a leitura.",
    saved_text="Retrato guardado no seu aparelho. Refaça daqui a alguns meses: a comparação dos retratos no tempo é a Temporalidade medida de verdade. Com três ou mais pessoas, a constelação mostra o que se repete em quem você mantém perto.",
    my_portraits_btn="Meus retratos e a constelação", another="Medir outra pessoa", share_closest="Mais próximo de: {t} ({p}%).", share_top="O que mais pesa: {list}.",
    share_default="Um retrato datado, nunca um veredito.",
    p_none_title="Nenhum retrato ainda", p_none_text="Faça a {link} para alguém. Os retratos ficam guardados aqui, só no seu aparelho.",
    const_kicker="Constelação · {n} pessoas", const_title="O que se repete em quem você mantém perto",
    const_text="Em todas as pessoas que você mediu, {hi} ficam altas e {lo} ficam baixas. É isso que você busca em quem deixa entrar, e é isso que você não busca. Esse é o seu retrato.",
    const_closed="Todos os seus retratos foram feitos em momentos fechados para conexão. O que se vê aqui pode ser o momento, não o padrão. Refaça quando estiver mais aberto.",
    apego_low="Você se descreve como pouco apegado na Autodescoberta, mas marca Posse alta em quem mede. O que você faz é diferente do que acha que é.",
    apego_high="Você se descreve como muito apegado, mas Posse e Dependência ficam baixas nos seus retratos. Talvez o apego que você sente não apareça do jeito que imagina.",
    self_gap="Você busca nos outros o que não dá a si mesmo: {list} ficam altas em quem você mantém perto e baixas no seu Autoamor.",
    const_need="A constelação aparece quando houver retratos de três ou mais pessoas diferentes. Você tem {n}.",
    saved_title="Retratos guardados", portraits_pl="retratos", portrait_sg="retrato", deep_label="profunda", quick_label="rápida",
    changed="Mudou desde o retrato anterior: {d}", unchanged="Quase nada mudou desde o retrato anterior.", delete_="Apagar este retrato",
    confirm_delete="Apagar este retrato? Não dá para desfazer.",
    sl_title="A mesma régua, apontada para dentro", sl_text="Dezoito afirmações, cada uma com nota de 1 (nada) a 5 (totalmente). Responda sobre como você se trata hoje, não sobre como gostaria.",
    sl_deficit="Déficit de amor-próprio: Afeto, Suporte, Proteção, Confiança, Liberdade e Investimento em você ficam baixos. Você cuida dos outros melhor do que de si.",
    sl_inflation="Inflação: Admiração, Atração e Paixão por si mesmo altas com Afeto e Abertura baixas. Amor-próprio não é narcisismo; a diferença está em conseguir olhar para o que é feio em si com gentileza, e aqui a gentileza está baixa.",
    sl_shadows="Sombras altas: vergonha, autocrítica ou autodesprezo pesam. A autocompaixão de Neff começa aqui: tratar-se como trataria um amigo no mesmo erro.",
    sl_dependence="Dependência de aprovação alta. Isso infla a Dependência nos seus retratos dos outros e rebaixa a Reciprocidade percebida.",
    sl_freedom="Você se dá pouca liberdade de ser quem é e de mudar. Vale olhar de onde isso vem: de você, ou de alguém que te controla. Se for o segundo caso, a culpa não é sua, e o aviso mostra onde procurar ajuda.",
    sl_balanced="Nenhum dos dois polos: nem déficit nem inflação. O retrato é equilibrado; refaça daqui a alguns meses.",
    sl_result="Como você se ama, hoje", sl_gap="Você busca nos outros exatamente o que não dá a si mesmo: {list} ficam altas nos seus retratos e baixas aqui.",
    redo="Refazer", sl_share_title="Como eu me amo, hoje",
    layers=[["A", "Eu sinto", "Quanto eu sinto disso por você?"], ["B", "Eu acho que você sente", "Quanto acho que você sente disso por mim?"],
            ["C", "Acordado", "Quanto disso faz parte do que combinamos explicitamente?"], ["D", "Suposto", "Quanto disso eu suponho combinado, sem termos dito?"]],
    c_answered="{me} já respondeu. Agora é a sua vez.", c_who="Quem são vocês?",
    c_alone_p2="Você responde sozinho, sem ver as respostas de {me}. O cruzamento aparece no fim, aqui no seu aparelho.",
    c_alone_p1="Cada um responde sozinho. Você responde primeiro, manda o link para a outra pessoa, e o cruzamento aparece quando ela terminar. Nada vai para servidor nenhum. A outra pessoa vai ver o que você respondeu. Se você tem medo da reação dela, não responda este teste nem mande o link.",
    your_name="Seu nome", other_name="Nome da outra pessoa", finish="Terminar",
    c_done_p2="Pronto. Veja o cruzamento e mande o link de volta.", c_done_p1="Pronto. Agora mande este link para {you}.",
    c_p2_text="O cruzamento das respostas está abaixo. Mande o link para {me} ver o mesmo resultado.",
    c_p1_text="Quando {you} abrir o link e responder, o cruzamento aparece no outro aparelho. Para ver também, peça o link final de volta.",
    copy_link="Copiar link", copied="Copiado", copy_fail="Não deu para copiar sozinho. O link está selecionado: copie à mão.", share_sys="Compartilhar", link_warn="Quem tem o link tem as respostas. Mande só para a pessoa certa.",
    c_kicker="Teste de Casal", g_read="O que {a} sente × o que {b} acha que {a} sente", who_read="leitura", g_each="O que cada um sente", who_asym="assimetria",
    g_agreed="O que cada um acha que foi combinado", who_agreed="acordado", g_assumed="O que cada um supõe combinado, sem ter dito", who_assumed="suposto",
    c_title="Onde as percepções não coincidem", legend="Rosa: o que {x} sente. Escuro: o que {y} sente.", talk_title="Falem sobre isto",
    talk_text="As três maiores lacunas. Uma lacuna de leitura é o que um sente contra o que o outro acha que ele sente. A lacuna do suposto é a mais traiçoeira: dois contratos implícitos diferentes, nenhum dos dois falado.",
    vs="{a} contra {b}", lp_owner="{x} se sente preso (Liberdade {l}) e {y} marca Posse {p}. As duas respostas se encontram. Se há medo, ameaça ou controle por trás delas, isso não é assunto para teste: veja os canais de ajuda no aviso.",
    lp_self="{x} se sente preso, mas {y} marca Posse baixa. Pode ser culpa, dever ou dependência, ou pode ser controle que {y} não percebe ou não admite. Leve a sério o que {x} sente antes do número.",
    cd_text="Em {list}, pelo menos um de vocês confunde o que foi dito com o que supõe. Vale dizer em voz alta o que cada um acha que está combinado.",
    lp_title="Liberdade e Posse", tastes_common="Gostos em comum", tastes_none="Nenhuma etiqueta em comum. Compatibilidade de convívio não é tudo, mas vale conversar.",
    all_gaps="Todas as lacunas", th_prop="Propriedade", th_gap="Lacuna", th_values="Valores", gaps_note="Só as lacunas de 3 ou mais. O teste é um começo de conversa, não um veredito.",
    c_share_title="{x} e {y}: onde as percepções não coincidem",
    sd_title="Quem você é no amor e no sexo",
    sd_text1="Em toda régua, a posição mais à esquerda é a que a sociedade presume de alguém até prova em contrário. Não é o certo, nem o saudável, nem o mais comum: é o presumido. A distância entre onde você está e onde a sociedade te presume é o que você precisa explicar, esconder ou defender no dia a dia. Nas réguas em que o presumido cai no centro, a marca mostra onde.",
    sd_text2="Embaixo de cada régua, a variabilidade: quanto a sua posição muda. Com variabilidade, a régua mostra um trecho em vez de um ponto.",
    variability="Variabilidade", vari_labels=["sempre igual", "quase sempre igual", "varia um pouco", "varia", "varia muito", "varia o tempo todo"],
    sheet="Ficha da régua", sheet_why0="Por que a esquerda é o presumido", sheet_not="O que não mede", sheet_links="Com o que se liga", sheet_pos="As cinco posições",
    tastes_title="Gostos", tastes_text="Sem régua e sem presumido: gosto não tem padrão. Serve só para a Compatibilidade de convívio no Teste de Casal.",
    sd_save="Guardar o mapa de si", map_kicker="Mapa de si", map_title="Onde você está, e onde a sociedade te presume", map_short="Meu mapa de si",
    sd_far="Você está longe do presumido em {list}. É o que você precisa explicar, esconder ou defender no dia a dia, e não é um defeito: é informação.",
    sd_near="Você está perto do presumido em quase tudo. A sociedade não te cobra explicações; isso também diz algo.",
    sd_variable="Sua posição varia muito em {list}. Leia o trecho, não o ponto: você não é uma média.",
    sd_const_link="A constelação, em {link}, cruza este mapa com o que você faz de fato nos seus vínculos.", my_portraits="Meus retratos",
    sd_local="Guardado só no seu aparelho. Não há link de compartilhamento; a imagem, se você baixar, mostra só as posições.",
    sd_share_btn="Baixar imagem do mapa", sd_far_short="Longe do presumido em {list}.", sd_near_short="Perto do presumido em quase tudo.",
    sd_legend="A marca escura é onde a sociedade presume; o ponto rosa é onde eu estou.",
    st_who="Sobre quem é a dúvida?",
    st_steps=["Linhas vermelhas: o que não entra na balança.", "O que pesa a favor: as coisas boas, com nota.", "O que pesa contra: as coisas ruins, com nota.", "Por que você fica. No fim, a tabela com os pesos, para você pesar tudo."],
    st_red_title="Linhas vermelhas", st_red_text="Estas não entram na balança. Responda com honestidade: ninguém vê além de você.",
    st_pros="O que pesa a favor", st_cons="O que pesa contra", st_hint="De 0 (nada) a 10 (totalmente), sobre {nome} hoje.",
    st_why="Por que você fica?", st_why_text="Marque todas as que valem. Não há resposta certa.", st_see="Ver a balança", st_balance="A balança",
    lk_title="Este link está incompleto",
    lk_text="Uma parte do endereço se perdeu no caminho. Peça à pessoa que mande o link de novo, copiado inteiro.",
    lk_new="Começar um teste novo",
    th_diff="Diferença",
    sd_mine="Esta é a minha posição",
    sd_loose="Não confirmadas",
    sd_loose_text="Estas réguas foram gravadas na posição de partida, talvez sem você ter mexido nelas. Elas não contam nas leituras nem vão para o Teste de Casal. Para confirmar, abra Mais réguas, mova a régua ou marque a caixa Esta é a minha posição, e salve.",
    st_skip="Ir direto ao resultado", st_see_safe="Ver o resultado", st_safety="A sua segurança vem primeiro",
    st_will_save="No fim, este aparelho guarda o nome, a data e as porcentagens deste teste. Quem usa o aparelho pode encontrar; dá para apagar com um botão. Se você marcar violência, ameaça, coerção ou controle, nada é salvo.",
    st_saved="Este teste fica guardado neste aparelho: o nome, a data e as porcentagens. Quem usa o aparelho pode encontrar.",
    st_saved_old="Há um teste anterior guardado neste aparelho, de {d}, com o nome e as porcentagens. Quem usa o aparelho pode encontrar.",
    st_not_saved="Este resultado não foi salvo neste aparelho.", st_not_kept="Este teste não está salvo neste aparelho.",
    st_erase="Apagar o teste salvo neste aparelho", st_erased="Apagado. A visita a esta página ainda pode aparecer no histórico do navegador.", st_erase_fail="Não foi possível apagar por aqui. Limpe os dados deste site nas configurações do navegador.",
    flag_help="Se você tem medo da pessoa, ou se ela vigia, ameaça ou proíbe, isso não é assunto de escala: {link}.", flag_help_link="veja os canais de ajuda",
    st_no_red="Nenhuma linha vermelha marcada.", st_adjust="Ajuste os pesos",
    st_adjust_text="A nota é o que você sente; o peso é quanto isso importa para você. Mude os pesos e a balança recalcula.",
    st_for="A favor", st_against="Contra", st_share_btn="Baixar imagem da balança", st_to_couple="Levar para o Teste de Casal",
    st_img_note="A imagem não mostra as linhas vermelhas.", th_item="Item", th_score="Nota", th_weight="Peso",
    st_of_love="de amor ({list})", st_of_prison="de prisão ({list})", st_of_resp="de responsabilidade ({list})",
    st_weighs_for="Pesa a favor:", st_weighs_against="Pesa contra:", st_reasons_line="Razões para ficar:", st_reading="Leitura",
    st_share_title="A balança com {nome}, hoje", st_few_for="Pouca coisa pesa a favor.", st_few_against="Pouca coisa pesa contra.",
    and_=" e ", st_cons_fallback="o conjunto, mais do que um item só", none_f="nenhuma",
    mf_title="Quais destas você usa?", mf_text="Marque as flags que você de fato usa para decidir quem deixa entrar. O resultado diz quais propriedades você vigia e quais ignora.",
    mf_see="Ver o que isso diz", mf_watch="Você vigia {w}", mf_ignore=" e não tem flag nenhuma para {i}",
    mf_reds="Quase só red flags: você procura ameaça mais do que procura sinal de que vai dar certo. Pode vir de algo que você viveu, ou pode ser um bom critério. Se você marcou pensando em alguém que te assusta, leve a sério e procure ajuda.",
    mf_greens="Quase só green flags: você procura o que dá certo e vigia pouco o que ameaça. O falso verde (charme, beleza, intensidade) é o atalho mais caro do amor.",
    mf_balanced="Red e green em equilíbrio.", mf_footer="A lista de flags de uma pessoa é tão reveladora quanto o conjunto das pessoas que ela mantém perto.",
)

PAGES = dict(
    footer="Um projeto da BiblioVerse.", about="Sobre", privacy="Privacidade", nav_aria="Seções", loading="Carregando…",
    noscript="As ferramentas precisam de JavaScript. O conteúdo da teoria funciona sem.",
    home_title="The Love Theory · Como amamos", open="Abrir →", do_scale="Fazer a Escala do Amor", read_theory="Ler a teoria",
    studio="estúdio do amor", oval_caption="por onde começar", toc_aria="Índice das ferramentas", thesis_title="Dizemos quem somos pelas pessoas que mantemos por perto",
    tools_title="Sete ferramentas",
    theory=dict(kicker="A teoria", title="Tudo o que forma um amor",
                lead="Amor é uma palavra só para uma mistura de coisas diferentes. Aqui a mistura é aberta em dezoito propriedades, cada uma com suas partes, suas raízes e seu jeito de aparecer.",
                desc="As dezoito propriedades que formam um amor, os mecanismos, os moduladores, o tempo, as flags, os tipos.",
                pages=[("model", "O modelo", "Propriedade, valor, retrato, variabilidade, e de onde vem a imagem que fazemos de alguém."),
                       ("mechanisms", "Mecanismos", "De onde cada propriedade vem e como aparece: raiz, traço de expressão, comportamento. O ciúme como caso-modelo."),
                       ("modulators", "Moduladores", "Quem sente: apego, personalidade, trauma, momento, carência, papel de gênero."),
                       ("time", "O que o tempo faz", "Por que a paixão cai, o que pode crescer, e o que sustenta a vontade de estar junto."),
                       ("flags", "Red flags e green flags", "A heurística do amor: os atalhos que usamos, ligados às propriedades que preveem, e quando erram."),
                       ("types", "Tipos de amor", "Gregos, Sternberg, Lee; por relação, por estrutura, por fase."),
                       ("sexuality", "Sexualidade e atração", "Orientação sexual e romântica, tipos de atração, papel de gênero, libido, os três sistemas de Fisher."),
                       ("theories", "Teorias de referência", "O que já foi dito, em que a Love Theory concorda e onde expande.")],
                props_title="As dezoito propriedades", props_lead="Agrupadas pelo que fazem no vínculo. Cada uma é um eixo independente: o valor de uma não puxa o de outra, e zero é um valor legítimo."),
    prop=dict(kicker="Propriedade {n} · {group}", subs="Subpropriedades", note="Nota", from_title="De onde vem", from_lead="O mesmo valor pode ter raízes diferentes. Para {name}, as mais comuns:",
              how_title="Como aparece", aggr="Expressão agressiva", peaceful="Expressão pacífica", how_note="O traço não muda o valor; muda o que o outro vê. Pacificidade não é ausência: é o mesmo valor sem barulho.",
              flags_title="Flags que preveem esta propriedade", false_="falsa", all_flags="Todas as flags.", inward_title="Apontada para dentro", measure="Medir {name} em alguém",
              desc="{name}: {lead} Subpropriedades, raízes, expressão e a pergunta de amor-próprio."),
    model=dict(kicker="O modelo", vocab="Vocabulário", th=("Termo", "O que é", "Exemplo"), rules="Regras do modelo"),
    mech=dict(kicker="Mecanismos", title="Da característica ao comportamento",
              lead="A escala responde quanto. Falta responder por quê e como. Duas pessoas com Posse 7 podem estar vivendo coisas opostas, e o parceiro de cada uma vê comportamentos diferentes.",
              desc="Raiz, propriedade, traço de expressão e comportamento. O ciúme como caso-modelo em sete raízes.",
              chain="raiz → propriedade → traço de expressão → comportamento",
              chain_text="A raiz é de onde o valor vem (apego, trauma, cultura, crença, escassez, projeção). O traço de expressão é o filtro de personalidade que decide a forma (agressivo ou pacífico). O comportamento é o que o outro vê. É só ele que o outro vê.",
              rules=[("Equifinalidade", "Raízes diferentes, mesmo valor", "Posse 7 por medo e Posse 7 por sentir-se dono marcam igual na escala."),
                     ("Multifinalidade", "Mesma raiz, comportamentos diferentes", "O mesmo medo de perder vira escândalo num agressivo e grude silencioso num pacífico."),
                     ("Raízes transversais", "O momento e a carência", "Uma pessoa fechada marca tudo baixo em todo mundo; uma pessoa carente marca tudo alto. Nenhum dos dois é o padrão dela.")],
              sig_title="A assinatura da raiz", sig_lead="A raiz deixa três marcas que a escala captura sem perguntar por que você sente isso.",
              sig=[("1", "A emoção que acompanha", "Raiva, medo, vergonha e ressentimento são raízes diferentes falando."), ("2", "O gatilho", "O que precisa acontecer para o valor subir."), ("3", "O que a pessoa quer", "Obediência, garantia, ser escolhida, mais tempo, prova.")],
              case_title="Caso-modelo: Posse e ciúme",
              case_lead="Ciúme vem da ideia de propriedade ou do medo de perder e de dividir? Dos dois, e de mais cinco raízes, e cada uma gera um ciúme diferente. Ciúme é um nome só para pelo menos sete mecanismos.",
              th=("Raiz", "Emoção", "Gatilho", "O que quer", "Expressão agressiva", "Expressão pacífica"),
              case_note="Raiva aponta para propriedade; medo para perda; vergonha para comparação; ressentimento para escassez. Propriedade dispara sem rival: basta a autonomia do outro. Medo de perder precisa de ameaça, ainda que imaginária. Comparação precisa de rival concreto. Escassez precisa de tempo dividido. O que a pessoa pede depois da crise entrega a raiz: regra, garantia, elogio, tempo, prova.",
              case_cards=[("Ciúme não é inveja", "Ciúme é triangular (eu, ela, um terceiro) e teme perder o que tem. Inveja é dupla (eu e quem tem o que eu quero)."),
                          ("A raiz histórica da propriedade é literal", "O casamento como contrato de posse, a mulher como bem transferido, o adultério como crime contra o marido. O ciúme por propriedade é o resíduo desse modelo falando na primeira pessoa."),
                          ("Compersão", "Sentir alegria com a alegria do parceiro com outro é o inverso do ciúme, e mostra que o valor de Posse pode chegar perto de zero por escolha e treino.")],
              expr_title="O traço de expressão: agressividade e pacificidade",
              expr_lead="O traço não muda o valor; muda o que o outro vê. É o que mais confunde o Teste de Casal: o pacífico é lido como quem não tem ciúme e o agressivo como quem tem ciúme demais, quando os dois podem ter o mesmo 7.",
              expr_th=("Propriedade", "Expressão agressiva", "Expressão pacífica"),
              expr_cards=[("Pacificidade não é ausência", "É o mesmo valor sem barulho. 'Nunca brigamos' com Abertura 2 não é paz; é um canal fechado."),
                          ("Os dois extremos têm sombra própria", "O agressivo tende a controle e violência; o pacífico, a agressividade passiva, ressentimento acumulado e explosões tardias. O ponto saudável tem nome: assertividade.")],
              roots_title="As raízes de cada propriedade"),
    modul=dict(kicker="Moduladores", title="Quem sente", lead="Cada valor passa pelo filtro de quem responde. O site explica os moduladores aqui, mede os principais na Autodescoberta e mede o de estado no termômetro antes de cada escala.",
               desc="Apego, personalidade, papel de gênero, agressividade, trauma, momento, carência: o que deforma o valor.", th=("Modulador", "Como deforma o valor", "Base"),
               note="Em cada resultado, uma nota curta: na Love Theory, quem tem apego ansioso pode marcar Posse mais alto do que o vínculo justifica. Se você se reconhece, leia o seu valor um pouco abaixo. É hipótese da teoria, não correção medida."),
    time=dict(kicker="O tempo", btn1="Medir a Novidade num vínculo", btn2="A propriedade Temporalidade"),
    flags=dict(kicker="Heurística do amor", title="Red flags e green flags",
               lead="Ninguém mede dezoito propriedades antes de decidir se deixa alguém entrar. Usamos atalhos: sinais rápidos, aprendidos por experiência, cultura e biologia, que preveem se a pessoa ameaça ou tende a dar certo. A heurística é a camada rápida da teoria; a escala é a lenta. As duas erram de jeitos diferentes.",
               desc="A heurística do amor: cada flag ligada às propriedades que prevê, e quando é falsa. Marque as suas.",
               how_title="Como uma flag funciona", how_lead="Uma flag é um sinal observável (comportamento, frase, hábito) que o cérebro converte em previsão de valor para uma ou mais propriedades, antes de ter prova.",
               th=("Cor", "Sinal", "Propriedades que prevê", "Tipo", "Quando é falsa"), kinds_title="Três tipos de flag",
               kinds=[("Caráter", "As mais confiáveis", "Preveem Confiança, Admiração e Sombras. O caráter tende a mudar devagar na vida adulta."), ("Dinâmica", "Dependem da dupla", "Preveem Posse, Dependência, Abertura, Liberdade e Reciprocidade. Alguém pode ser red flag para mim e green para outra pessoa."), ("Compatibilidade", "Boa para mim, agora", "Preveem Compatibilidade, Temporalidade e Compromisso. Não dizem se a pessoa é boa; dizem se é boa para mim neste momento.")],
               err_title="Onde a heurística erra",
               errs=[("Falso vermelho", "O trauma pode pintar de vermelho o que é neutro. Quem foi traído pode ler atraso de resposta como infidelidade. A flag pode estar no leitor. Medo, ameaça e controle não são falso vermelho."), ("Falso verde", "Charme, beleza, status e intensidade são lidos como green flags e não preveem nada de Confiança ou Compromisso. O efeito halo é a heurística mais cara do amor."), ("Beige flags", "Sinais que não preveem nada mas o leitor trata como se previssem: gosto musical, time, signo."), ("Flag cultural", "O que é red numa cultura é green em outra: afeto em público, dividir a conta. Há culturas que também leem o ciúme como prova de amor, mas controle, isolamento e ameaça são red em qualquer lugar.")],
               mine_title="Minhas flags", mine_lead="As flags que você usa dizem o que você teme e o que você busca. Quem tem dez red flags sobre controle e nenhuma sobre frieza está contando a própria história."),
    types=dict(kicker="Tipos de amor", title="Regiões do espaço de retratos", desc="Eros, philia, storge, agape, ludus, pragma, mania; Sternberg; por relação, por estrutura, por fase.",
               profiles_title="Os tipos e seus perfis-padrão", profiles_lead="Os valores são os que definem o tipo; as outras propriedades ficam livres. A Escala do Amor compara o seu retrato com cada um destes.",
               by_relation="Por tipo de relação", by_structure="Por estrutura", by_phase="Por fase"),
    sex=dict(kicker="Sexualidade e atração", btn1="Fazer a Autodescoberta", btn2="A propriedade Atração"),
    theories=dict(kicker="Teorias de referência", title="O que já foi dito", lead="Para o site conversar e não reinventar. Onde a evidência é fraca ou contestada, a tabela diz.",
                  desc="Sternberg, Lee, Rubin, Hatfield, Bowlby, Rusbult, Fisher, Tennov, Gottman, Fromm, hooks, Neff, Aron, Perel e outras.", th=("Teoria", "Autor", "O que oferece"),
                  differs_title="Onde a Love Theory se diferencia",
                  differs=[("1", "Uma régua só", "Para amizade, romance, família e fã. A maioria das escalas de amor foi feita para o romance; há questionários de apego que também cobrem pais e amigos."), ("2", "A constelação", "Não encontramos outro teste que meça o conjunto das pessoas por perto para extrair o padrão de quem mede."), ("3", "As quatro camadas", "Sinto, acho que você sente, combinado, suposto. Comparar o que cada um acha que o outro pensa é estudado desde os anos 1960; o novo aqui é pôr combinado e suposto lado a lado."), ("4", "Heurística ligada à escala", "Cada flag aponta para as propriedades que prevê e diz quando é falsa."), ("5", "Sombras no perfil", "Não em teste separado."), ("6", "Retrato datado", "Nunca 'seu tipo de amor é X'."), ("7", "Traço contra prática", "A Autodescoberta diz como a pessoa acha que funciona; a constelação mostra como funciona de fato.")]),
    tools=dict(
        scale=("Escala do Amor", "O que você sente por alguém, hoje: dezoito propriedades, um retrato datado, o tipo de amor mais próximo. A mesma régua para amizade, romance, família e fã.", "O que eu sinto por alguém, hoje?", "A mesma régua para amizade, romance, família, fã e animal de companhia. O resultado é um retrato datado: nunca um veredito. Refaça depois; compare."),
        portraits=("Meus retratos", "Os retratos guardados no seu aparelho, a comparação no tempo e a constelação: o que se repete em quem você mantém perto.", "O que se repete em quem você mantém perto", "Os retratos ficam só no seu aparelho. Com três ou mais pessoas medidas, a constelação sobrepõe os retratos e mostra o padrão: o seu."),
        couple=("Teste de Casal", "Cada um responde sozinho: o que sente, o que acha que o outro sente, o que combinou, o que supõe combinado. O cruzamento mostra onde as percepções não coincidem.", "As percepções que não coincidem", "Casal aqui é qualquer dupla: casal, dois amigos, irmãos, sócios. Cada um responde sozinho, em quatro camadas, e o cruzamento aparece no fim. As respostas viajam dentro do link; nada vai para servidor nenhum."),
        selflove=("Autoamor", "A mesma régua apontada para dentro: como você se ama, hoje. Sem confundir amor-próprio com narcisismo.", "A mesma régua, apontada para dentro", "Philautia. As dezoito propriedades reescritas na primeira pessoa. O resultado marca os dois polos: déficit de amor-próprio e inflação."),
        selfdiscover=("Autodescoberta", "Quem você é como pessoa que ama e deseja: dezoito réguas, cada uma com a posição que a sociedade presume marcada, mais a variabilidade e os gostos.", "Quem eu sou no amor e no sexo", "Não mede o que você sente por alguém nem como se trata; mede quem você é como pessoa que ama e deseja. Um mapa de si, sem tipo e sem rótulo, guardado só no seu aparelho."),
        stay=("Ficar ou ir?", "Devo ficar com essa pessoa? Linhas vermelhas que não entram na balança, prós e contras com pesos que você ajusta, e as razões para ficar separadas entre amor e prisão.", None, None),
    ),
    about_page=dict(kicker="Sobre", desc="O que é The Love Theory, o que não é, e como a privacidade funciona: nada sai do seu aparelho."),
    nf=dict(title="Essa página não existe.", lead="Talvez ela tenha mudado de lugar.", cta="Ir para o início"),
)

# ---------------------------------------------------------------------------
# Extras (2026-11-27): prós e contras opcionais, réguas extras, linguagens de afeto, Ambiente
# ---------------------------------------------------------------------------
STAY["pros_more"] = [
    dict(id="carinho_r", q="Recebo o carinho e o toque de que preciso.", prop="afeto"),
    dict(id="trabalho_r", q="Nós vimos antes do trabalho dela.", prop="investimento"),
    dict(id="privacidade_r", q="Temos a nossa própria vida, com privacidade.", prop="liberdade"),
    dict(id="sexo_r", q="Nossa vida sexual evolui, e a gente conversa sobre isso.", q_amigo="Nossa amizade se renova; não parou no tempo.", prop="temporalidade"),
    dict(id="longe_r", q="Longe, ela se faz presente.", prop="suporte"),
    dict(id="horarios_r", q="Nossos horários encaixam.", prop="compatibilidade"),
    dict(id="iniciativa_r", q="A iniciativa é dos dois: planos, conversa, reparação.", prop="reciprocidade"),
    dict(id="vida_r", q="Ela tem vida própria.", prop="liberdade"),
    dict(id="interesses_r", q="Temos coisas que gostamos de fazer juntos.", prop="compatibilidade"),
    dict(id="redes_r", q="Temos acordo claro sobre redes e exclusividade.", prop="compromisso"),
    dict(id="confia_r", q="Ela confia no que eu decido.", prop="confianca"),
    dict(id="mede_r", q="Ela mede o que diz.", prop="abertura"),
    dict(id="saude_r", q="Ela cuida de si: corpo, sono, cabeça.", prop="compatibilidade"),
]
STAY["cons_more"] = [
    dict(id="carinho_c", q="Recebo pouco carinho e pouco toque.", prop="afeto"),
    dict(id="trabalho_c", q="O trabalho dela vem antes de nós.", prop="investimento"),
    dict(id="vicio_c", q="Ela tem um vício que eu não aceito.", prop="compatibilidade"),
    dict(id="privacidade_c", q="Não temos privacidade; a família dela pesa nas nossas decisões.", prop="liberdade"),
    dict(id="sexo_c", q="Nossa vida sexual parou no mesmo lugar.", q_amigo="Nossa amizade parou no tempo: só repetimos.", prop="temporalidade"),
    dict(id="longe_c", q="Quando estamos longe, ela some.", prop="suporte"),
    dict(id="horarios_c", q="Nossos horários quase não se encontram.", prop="compatibilidade"),
    dict(id="iniciativa_c", q="Toda iniciativa é minha: planos, conversa, reparação.", prop="reciprocidade"),
    dict(id="depende_c", q="Ela depende de mim para tudo.", prop="dependencia"),
    dict(id="interesses_c", q="Quase não temos interesses em comum.", prop="compatibilidade"),
    dict(id="redes_c", q="Não temos acordo sobre o que vale nas redes.", prop="posse"),
    dict(id="questiona_c", q="Ela questiona tudo o que faço.", prop="liberdade"),
    dict(id="machuca_c", q="Ela fala coisas que machucam sem perceber.", prop="sombras"),
    dict(id="saude_c", q="O estresse dela e o descuido com a saúde transbordam para mim.", prop="compatibilidade"),
]

_SOC = [s for s in SLIDERS if s["key"] == "sociabilidade"][0]
_SOC["name"] = "Sociabilidade (com quem já conheço)"
_SOC["measures"] = "Quanto o contato com gente conhecida te recarrega ou te esgota. Com estranhos é outra régua, no bloco extra."

SLIDERS += [
    dict(key="toque", slug="toque", group="vinculo", more=True, name="Toque", poles=("tátil", "avesso ao toque"),
         pos=["preciso de toque", "gosto de toque", "no meio", "pouco toque", "evito toque"], presumed=0,
         measures="Quanto você precisa, e aceita, de toque físico e demonstração de afeto.",
         pos_text=["Toque é como eu me sinto amado.", "Gosto de toque e de demonstração.", "Depende da pessoa e do momento.", "Prefiro pouco toque.", "Evito toque; afeto, para mim, é outra coisa."],
         why0="A sociedade presume que todo mundo gosta de toque.", not_="Não mede libido nem afeto: dá para amar muito e tocar pouco.", links="Com Afeto; e com uma lacuna do Teste de Casal: grude de um lado e aversão do outro."),
    dict(key="espaco", slug="espaco", group="vinculo", more=True, name="Necessidade de espaço", poles=("fusional", "independente"),
         pos=["tudo junto", "muito junto", "no meio", "bastante espaço", "muito espaço"], presumed=2,
         measures="Quanto você precisa de tempo e vida só seus dentro de um vínculo.",
         pos_text=["Quero fazer tudo junto.", "Prefiro muito tempo junto.", "Um pouco de cada.", "Preciso de bastante tempo só meu.", "Preciso de muito espaço; vidas separadas que se encontram."],
         why0="Presumido ao centro: a sociedade cobra nem grude nem distância.", not_="Não mede apego nem amor: dá para amar muito e precisar de muito espaço.", links="O que um chama de carinho o outro chama de grude; o Teste de Casal mostra a lacuna."),
    dict(key="velocidade-apego", slug="velocidade-apego", group="vinculo", more=True, name="Velocidade de apego", poles=("devagar", "rápido"),
         pos=["muito devagar", "devagar", "no meio", "rápido", "muito rápido"], presumed=2,
         measures="Quanto tempo você leva para mergulhar num vínculo.",
         pos_text=["Levo muito tempo para me entregar.", "Vou devagar.", "Depende da pessoa.", "Me entrego rápido.", "Mergulho de cabeça desde o começo."],
         why0="Presumido ao centro.", not_="Não é intensidade do apego: dá para se apegar rápido e pouco, ou devagar e muito.", links="Com Paixão e com a flag da intensidade na primeira semana."),
    dict(key="reatividade", slug="reatividade", group="base", more=True, name="Reatividade emocional", poles=("estável", "reativo"),
         pos=["muito estável", "estável", "no meio", "reativo", "muito reativo"], presumed=0,
         measures="Quanto as emoções sobem e descem com facilidade (o neuroticismo do Big Five).",
         pos_text=["Pouca coisa me tira do eixo.", "Sou estável na maior parte do tempo.", "Depende do dia.", "Minhas emoções sobem e descem fácil.", "Vivo em alta e baixa emocional."],
         why0="A sociedade presume o estável.", not_="Não é sensibilidade nem empatia; é o quanto o humor oscila.", links="Reatividade alta infla Posse e Sombras nos retratos."),
    dict(key="impulsividade", slug="impulsividade", group="base", more=True, name="Impulsividade", poles=("ponderado", "impulsivo"),
         pos=["muito ponderado", "ponderado", "no meio", "impulsivo", "muito impulsivo"], presumed=0,
         measures="Quanto você age antes de pensar.",
         pos_text=["Penso muito antes de agir.", "Costumo pensar antes.", "Depende.", "Ajo e penso depois.", "Ajo no impulso quase sempre."],
         why0="A sociedade presume o ponderado.", not_="Não é coragem nem espontaneidade afetiva.", links="Com o traço de expressão: o impulsivo tende ao confronto; o ponderado, ao silêncio."),
    dict(key="entusiasmo", slug="entusiasmo", group="base", more=True, name="Entusiasmo", poles=("se encanta fácil", "blasé"),
         pos=["me encanto com tudo", "me encanto fácil", "no meio", "difícil me impressionar", "blasé"], presumed=2,
         measures="Quão fácil é te impressionar e te encantar.",
         pos_text=["Tudo me encanta.", "Me encanto com facilidade.", "Depende.", "É difícil me impressionar.", "Quase nada me impressiona."],
         why0="Presumido ao centro.", not_="Não é alegria nem otimismo.", links="Com Paixão e Novidade: quem se encanta fácil sente a paixão mais forte e a monotonia mais cedo."),
    dict(key="cuidado", slug="cuidado", group="base", more=True, name="Ordem do cuidado", poles=("os outros primeiro", "eu primeiro"),
         pos=["sempre os outros", "os outros, quase sempre", "no meio", "eu, quase sempre", "sempre eu"], presumed=0,
         measures="Quem vem primeiro quando o cuidado precisa ser dividido: os outros ou você.",
         pos_text=["Cuido de todo mundo antes de mim.", "Os outros vêm antes, quase sempre.", "Equilibro.", "Cuido de mim antes, quase sempre.", "Eu venho primeiro, sempre."],
         why0="A sociedade presume o altruísta, e cobra isso; a ficha lembra que cuidar dos outros primeiro, sempre, tem custo.", not_="Não é egoísmo nem bondade; é ordem.", links="Com o Autoamor: os outros primeiro sempre costuma aparecer como déficit de Suporte e Proteção a si."),
    dict(key="relogio", slug="relogio", group="base", more=True, name="Relógio", poles=("diurno", "noturno"),
         pos=["bem diurno", "diurno", "tanto faz", "noturno", "bem noturno"], presumed=0,
         measures="Em que parte do dia você funciona melhor.",
         pos_text=["Rendo de manhã e apago cedo.", "Mais de dia.", "Tanto faz.", "Mais de noite.", "Vivo de noite."],
         why0="A sociedade presume o diurno: os horários do mundo são diurnos.", not_="Não é sociabilidade.", links="Compatibilidade de ritmo; o contra dos horários que não se encontram."),
    dict(key="lugar", slug="lugar", group="base", more=True, name="Lugar", poles=("natureza", "cidade grande"),
         pos=["mato, praia, silêncio", "lugar pequeno", "tanto faz", "cidade", "cidade grande"], presumed=2,
         measures="Onde você quer viver.",
         pos_text=["Natureza, silêncio, lugar pequeno.", "Lugar pequeno, com pouca gente.", "Tanto faz.", "Cidade.", "Cidade grande, movimento."],
         why0="Presumido ao centro.", not_="Não é gostar de sair.", links="Compatibilidade de projeto e linha de corte de lugar para viver."),
    dict(key="estranhos", slug="estranhos", group="base", more=True, name="Com estranhos", poles=("retraído", "expansivo"),
         pos=["fecho com estranhos", "retraído", "no meio", "aberto", "faço amigo em fila de banco"], presumed=0,
         measures="Como você é com quem acabou de conhecer, separado de como é com quem já conhece.",
         pos_text=["Fecho com quem não conheço.", "Demoro a me abrir.", "Depende.", "Me abro fácil.", "Converso com qualquer um."],
         why0="A sociedade presume o expansivo e chama o retraído de tímido.", not_="Não é introversão: há introvertidos expansivos com estranhos e extrovertidos retraídos.", links="Com Sociabilidade e com o contra de ficar isolado nos programas do outro."),
    dict(key="conversa", slug="conversa", group="vinculo", more=True, name="Conversa", poles=("leve", "profunda"),
         pos=["só o leve", "mais leve", "as duas", "mais profunda", "só o profundo"], presumed=2,
         measures="Que tipo de conversa te alimenta.",
         pos_text=["Gosto do papo leve; o resto cansa.", "Mais leve do que profundo.", "Gosto das duas.", "Prefiro o profundo.", "Papo leve me entedia."],
         why0="Presumido ao centro.", not_="Não é inteligência nem abertura sentimental.", links="Compatibilidade de convívio; o contra da falta de diálogo às vezes é só isto."),
    dict(key="ouvir-falar", slug="ouvir-falar", group="vinculo", more=True, name="Na conversa", poles=("ouço mais", "falo mais"),
         pos=["só ouço", "ouço mais", "equilibrado", "falo mais", "só falo"], presumed=2,
         measures="Quem ocupa a conversa quando você está nela.",
         pos_text=["Quase não falo.", "Ouço mais do que falo.", "Equilibrado.", "Falo mais do que ouço.", "Ocupo a conversa."],
         why0="Presumido ao centro.", not_="Ouvir não é receptividade: dá para ouvir muito e não receber nada.", links="Com Abertura, saída e entrada."),
    dict(key="canal", slug="canal", group="vinculo", more=True, name="Canal", poles=("texto", "voz"),
         pos=["só texto", "mais texto", "tanto faz", "mais voz", "só voz"], presumed=2,
         measures="Como você prefere se comunicar à distância.",
         pos_text=["Só mensagem escrita.", "Prefiro escrever.", "Tanto faz.", "Prefiro áudio ou ligação.", "Só voz; texto me esfria."],
         why0="Presumido ao centro.", not_="Não é abertura sentimental.", links="O contra de quem some à distância muitas vezes é só diferença de canal."),
    dict(key="redes", slug="redes", group="vinculo", more=True, name="Exposição nas redes", poles=("discreto", "expositivo"),
         pos=["não posto", "posto pouco", "no meio", "posto bastante", "posto tudo"], presumed=2,
         measures="Quanto da sua vida você mostra nas redes; não é sobre o casal, é sobre você.",
         pos_text=["Não posto nada.", "Posto pouco.", "Posto o normal.", "Posto bastante.", "Minha vida está nas redes."],
         why0="Presumido ao centro.", not_="Não é Vínculo em público, que é sobre mostrar o casal.", links="Com o contra do acordo sobre redes."),
    dict(key="dinheiro", slug="dinheiro", group="vinculo", more=True, name="Dinheiro", poles=("poupador", "gastador"),
         pos=["guardo tudo", "guardo", "no meio", "gasto", "gasto tudo"], presumed=2,
         measures="Sua relação com o dinheiro.",
         pos_text=["Guardo tudo; gastar me dói.", "Mais poupador.", "Equilibrado.", "Mais gastador.", "Gasto o que entra."],
         why0="Presumido ao centro.", not_="Não é generosidade.", links="Compatibilidade financeira; o mão de vaca de um é o gastador do outro."),
    dict(key="romantismo", slug="romantismo", group="vinculo", more=True, name="Romantismo", poles=("prático", "romântico"),
         pos=["nada romântico", "pouco", "no meio", "romântico", "muito romântico"], presumed=2,
         measures="Quanto você demonstra o romance: gestos, datas, surpresas, palavras.",
         pos_text=["Demonstro pelo prático; gesto romântico me constrange.", "Pouco.", "Às vezes.", "Gosto de gestos e datas.", "Vivo de gesto, surpresa e palavra."],
         why0="Presumido ao centro; a cultura cobra mais romantismo de uns do que de outros.", not_="Não é orientação romântica (sentir): dá para sentir muito e demonstrar pouco.", links="Com Abertura sentimental e com o contra de não ser romântico."),
]
SLIDERS.append(
    dict(key="status", slug="status", group="vinculo", more=True, name="Peso do status", poles=("pesa pouco", "pesa muito"),
         pos=["não pesa", "pesa pouco", "pesa", "pesa bastante", "pesa muito"], presumed=0,
         measures="Quanto o que a pessoa representa (prestígio, círculo, sucesso, beleza reconhecida) pesa na sua atração.",
         pos_text=["O que a pessoa representa não entra na conta.", "Pesa pouco; noto, mas não decide.", "Pesa: faz parte do que me atrai.", "Pesa bastante; é um dos primeiros filtros.", "Pesa muito; o lugar da pessoa no mundo me atrai tanto quanto ela."],
         why0="A sociedade finge que ninguém ama por status, e por isso presume a esquerda. Quase todo mundo pesa isso em algum grau; o problema não é pesar, é não saber que pesa.",
         not_="Não é admiração: admirar é olhar para o que a pessoa é; status é querer o que ela te dá socialmente. As duas costumam vir misturadas.",
         links="Com a subpropriedade de status da Atração, a raiz de Admiração por status, Vínculo em público e a dependência de aprovação no Autoamor."))
assert len(SLIDERS) == 35
for _s in SLIDERS:
    _s.setdefault("key", _s["slug"])

LOVE_LANGS = [("palavras", "Palavras"), ("tempo", "Tempo de qualidade"), ("presentes", "Presentes"), ("atos", "Atos de serviço"), ("toque", "Toque")]
TASTES.append(("ambiente", "Ambiente", ["calor", "frio", "praia", "montanha", "campo", "cidade", "silêncio", "movimento", "luz", "penumbra"]))

UI.update(
    more_sliders="Mais réguas", more_text="Dezoito réguas a mais, para quem quer um mapa mais fino. Só entram no mapa de si as que você mover ou confirmar.",
    langs_title="Linguagens de afeto", langs_text="Como você prefere dar e como prefere receber. Evidência fraca como teoria; útil como preferência, e o Teste de Casal mostra a lacuna.",
    langs_give="Como prefiro dar", langs_receive="Como prefiro receber",
    c_langs_title="Linguagens de afeto", c_langs_line="{x} dá por {give}; {y} prefere receber por {receive}.", c_langs_match="Encaixa em: {list}.", c_langs_none="Nenhum encaixe entre o que um dá e o que o outro prefere receber. É a lacuna mais barata de fechar: basta saber.",
    c_status_title="Vitrine e status", c_status_line="Para {x}, o que {y} representa: {v}. Para {y}, o que {x} representa: {w}.",
    c_status_gap="Um dos dois está na relação, em parte, pelo que o outro representa, e o outro talvez não saiba. Vale dizer.",
    c_status_both="Os dois pesam status, e sabem. Isso não é um problema; é um acordo.",
    st_more="Quero pesar mais coisas", st_more_text="Mais itens, para quem quer pesar tudo. Só contam na balança se você marcar a caixa abaixo.",
)
NAV = [("home", "Início"), ("theory", "Teoria"), ("scale", "Escala"), ("couple", "Casal"), ("selflove", "Autoamor"),
       ("selfdiscover", "Descoberta"), ("stay", "Ficar ou ir?"), ("portraits", "Retratos")]
SWITCH_LABEL = "EN"

# ---------------------------------------------------------------------------
# Glossário (2026-11-27): termos do site e termos relacionados. (grupo, termo, definição, chave de página ou None)
# ---------------------------------------------------------------------------
PATHS["glossary"] = "glossario.html"
GLOSSARY_GROUPS = [("modelo", "O modelo"), ("propriedades", "As dezoito propriedades"), ("mecanismos", "Mecanismos e moduladores"),
                   ("tipos", "Tipos de amor e estruturas"), ("sexualidade", "Sexualidade e atração"), ("ficar", "Ficar ou ir? e linhas vermelhas")]
GLOSSARY = [
    # --- modelo
    ("modelo", "Propriedade", "Aquilo que se sente por alguém: uma dimensão do vínculo, como Confiança ou Posse. O site tem dezoito.", "theory"),
    ("modelo", "Subpropriedade", "Um componente nomeável de uma propriedade. Confiança tem honestidade, lealdade, competência, previsibilidade, segurança emocional e física.", "theory"),
    ("modelo", "Item", "A pergunta concreta que mede uma subpropriedade na escala.", "scale"),
    ("modelo", "Valor", "A medida do que se sente, de 0 a 10, naquele momento. Zero é um valor legítimo.", "model"),
    ("modelo", "Peso", "Quanto uma propriedade importa para você, separado de quanto você sente dela. A diferença entre valor e peso é um dos resultados mais reveladores.", "model"),
    ("modelo", "Variabilidade", "Quanto um valor ou uma posição oscila no tempo. A palavra é variabilidade, não inconsistência: inconsistência julga, variabilidade descreve.", "model"),
    ("modelo", "Perfil", "O conjunto dos dezoito valores de uma pessoa por outra.", "model"),
    ("modelo", "Retrato", "Um perfil datado. O teste sempre gera um retrato, nunca uma verdade; por isso vale refazer.", "scale"),
    ("modelo", "Tipo de amor", "Uma região do espaço de retratos: um padrão reconhecível de propriedades altas e baixas, como philia ou storge. Nunca é meta.", "types"),
    ("modelo", "Modulador", "O que, em quem sente, deforma o valor: apego, personalidade, trauma, momento, carência, papel de gênero.", "modulators"),
    ("modelo", "Sombra", "Propriedade de sinal negativo que também compõe o vínculo: mágoa, rivalidade, medo, desprezo. No radar, é a camada cinza.", "theory"),
    ("modelo", "Raiz", "De onde um valor vem. O mesmo valor pode ter raízes diferentes: Posse 7 por medo de perder ou por sentir-se dono.", "mechanisms"),
    ("modelo", "Traço de expressão", "Como um valor aparece para fora. O mesmo valor sai diferente num agressivo e num pacífico.", "mechanisms"),
    ("modelo", "Mecanismo", "A cadeia inteira: raiz, propriedade, traço de expressão, comportamento. É só o comportamento que o outro vê.", "mechanisms"),
    ("modelo", "Heurística", "O atalho que usamos para prever se vai dar certo: as red flags e green flags.", "flags"),
    ("modelo", "Constelação", "A sobreposição dos retratos de três ou mais pessoas: o que se repete em quem você mantém perto é um retrato de você.", "portraits"),
    ("modelo", "Linha de corte", "Uma subpropriedade de Compatibilidade que é binária, não escala: filhos, religião, lugar para viver, o que se come.", "theory"),
    ("modelo", "Termômetro de disponibilidade", "Cinco itens antes da escala que medem quão aberta ou fechada para conexão a pessoa está agora. Não altera os valores; altera a leitura.", "scale"),
    ("modelo", "Mapa de si", "O resultado da Autodescoberta: onde você está em cada régua, e onde a sociedade te presume.", "selfdiscover"),
    ("modelo", "Presumido (regra da esquerda)", "Em toda régua, a posição mais à esquerda é a que a sociedade presume de alguém até prova em contrário. Não é o certo nem o comum: é o presumido.", "selfdiscover"),
    ("modelo", "Equifinalidade", "Raízes diferentes chegam ao mesmo valor. Posse 7 por medo e Posse 7 por propriedade marcam igual na escala.", "mechanisms"),
    ("modelo", "Multifinalidade", "A mesma raiz produz comportamentos diferentes. O mesmo medo de perder vira escândalo num agressivo e grude silencioso num pacífico.", "mechanisms"),
    ("modelo", "Raiz transversal", "Uma raiz que deforma todos os valores de uma vez: o momento (fechado para conexão) e a carência (tudo alto).", "mechanisms"),
    ("modelo", "Fontes do valor", "De onde vem a imagem que você faz de alguém: percepção direta, expectativa, descobertas positivas e negativas, reputação, aprovação do círculo.", "model"),
    ("modelo", "Expectativa (valor esperado)", "O que você esperava sentir ou encontrar antes de conhecer a pessoa. Expectativa alta é a matéria-prima da idealização.", "model"),
    ("modelo", "Descoberta", "O que subiu ou baixou o valor com o tempo. A distância entre esperado e sentido é a história do vínculo contada em descobertas.", "model"),
    ("modelo", "Reputação", "O que dizem da pessoa. Pesa em Confiança e Admiração antes de qualquer prova; é a maior fonte de flags emprestadas.", "model"),
    ("modelo", "Aprovação do círculo", "O que amigos e família dizem do vínculo. Prevê duração melhor do que o senso comum admite; o efeito Romeu e Julieta não se confirmou.", "model"),
    # --- propriedades
    ("propriedades", "Atração", "O que me puxa para a pessoa: física, charme, sexual, fetiche, intelectual, química, status, estética.", "prop:atracao"),
    ("propriedades", "Paixão", "Quanto a pessoa ocupa meu espaço mental: frequência de pensamento, euforia, idealização, urgência, fascínio, obsessão.", "prop:paixao"),
    ("propriedades", "Admiração", "O que me eleva na pessoa: caráter, talento, conquistas, estilo, coragem, respeito, orgulho, inspiração. Dá para amar sem admirar.", "prop:admiracao"),
    ("propriedades", "Afeto", "O calor: ternura, cuidado, saudade, conforto na presença, toque não sexual, compaixão.", "prop:afeto"),
    ("propriedades", "Intimidade", "O quanto nos conhecemos: o estoque do que já se sabe. Diferente de Abertura, que é o canal aberto agora.", "prop:intimidade"),
    ("propriedades", "Abertura", "O canal entre nós, nas duas direções: saída (abertura sentimental, o que mostro) e entrada (receptividade, o que recebo).", "prop:abertura"),
    ("propriedades", "Abertura sentimental", "A saída do canal: quanto do que sinto eu digo e mostro, inclusive o que escondo.", "prop:abertura"),
    ("propriedades", "Receptividade sentimental", "A entrada do canal: quanto estou disposto a receber o que o outro sente, sem me defender nem minimizar.", "prop:abertura"),
    ("propriedades", "Compatibilidade", "O quanto nossas vidas encaixam: valores, vida prática, íntima, convívio, projeto. Encaixe, não admiração.", "prop:compatibilidade"),
    ("propriedades", "Confiança", "O quanto me sinto seguro: honestidade, lealdade, competência, previsibilidade, segurança emocional e física.", "prop:confianca"),
    ("propriedades", "Suporte", "O que ela faz por mim e eu por ela: emocional, prático, material, disponibilidade. Tem duas direções, dou e recebo.", "prop:suporte"),
    ("propriedades", "Proteção", "Eu me coloco entre ela e o que a ameaça. A sombra é a superproteção, que vira controle.", "prop:protecao"),
    ("propriedades", "Investimento", "O que eu gasto nela: tempo, dinheiro, energia, prioridade, custo de oportunidade, sacrifício.", "prop:investimento"),
    ("propriedades", "Compromisso", "A decisão de ficar: intenção, planos, exclusividade acordada, resistência a alternativas, dever, hábito.", "prop:compromisso"),
    ("propriedades", "Posse", "O quanto quero que ela seja minha: ciúme, exclusividade desejada, controle, medo de perda, comparação, territorialidade.", "prop:posse"),
    ("propriedades", "Dependência", "O quanto preciso dela: emocional, prática, social, identitária, fusão. Posse é quero te ter; dependência é não consigo sem você.", "prop:dependencia"),
    ("propriedades", "Liberdade", "Quanto eu continuo sendo eu dentro do vínculo. O lado recebido da Posse do outro; baixa, é sentir-se preso.", "prop:liberdade"),
    ("propriedades", "Temporalidade", "A forma do vínculo no tempo: duração, frequência, ritmo, fase, projeção, nostalgia, novidade, monotonia.", "prop:temporalidade"),
    ("propriedades", "Reciprocidade", "O que acho que volta: percepção de ser amado, equilíbrio de esforço, gratidão, dívida, assimetria conhecida.", "prop:reciprocidade"),
    ("propriedades", "Sombras", "O que compõe o vínculo com sinal negativo: mágoa, rivalidade, medo, raiva, desprezo, tédio, pena, vergonha.", "prop:sombras"),
    ("propriedades", "Novidade e monotonia", "Quanto ainda há de novo entre nós, e a rotina que apaga. É o que o tempo faz com a Paixão.", "time"),
    # --- mecanismos e moduladores
    ("mecanismos", "Apego", "O modo como alguém se liga e reage à distância e à perda. Traço de quem sente, não valor do vínculo.", "modulators"),
    ("mecanismos", "Apego seguro", "Confia, pede, deixa ir, volta. Lê os valores mais perto do real.", "modulators"),
    ("mecanismos", "Apego ansioso", "Teme o abandono; eleva Posse, Dependência e Paixão; marca ameaça onde não há.", "modulators"),
    ("mecanismos", "Apego evitativo", "Fecha por padrão; rebaixa Abertura, Intimidade e a Dependência declarada.", "modulators"),
    ("mecanismos", "Apego desorganizado", "Quer e teme ao mesmo tempo; oscila entre ansioso e evitativo. Comum depois de abuso.", "modulators"),
    ("mecanismos", "Big Five", "Os cinco grandes traços de personalidade: abertura à experiência, conscienciosidade, extroversão, amabilidade, neuroticismo.", "modulators"),
    ("mecanismos", "Neuroticismo", "A tendência a emoções negativas intensas e oscilantes. No site, a régua Reatividade emocional.", "selfdiscover"),
    ("mecanismos", "Carência", "Fome de vínculo: não é falta de contato, é falta de ser cuidado. Infla Dependência, Paixão, Investimento e Posse; rebaixa a exigência.", "modulators"),
    ("mecanismos", "Solidão", "Falta de contato. Não é carência: dá para estar cercado de gente e carente, ou sozinho e inteiro.", "modulators"),
    ("mecanismos", "Disponibilidade para conexão", "O estado, não o traço: quão aberta ou fechada a pessoa está agora para deixar alguém entrar.", "modulators"),
    ("mecanismos", "Janela de tolerância", "A faixa em que uma pessoa consegue sentir sem fechar nem explodir (Siegel). Fora dela, os valores saem distorcidos.", "modulators"),
    ("mecanismos", "Papel de gênero", "O roteiro que a sociedade atribui a cada gênero dentro do vínculo: quem provê, cuida, inicia, cede, protege, se emociona.", "modulators"),
    ("mecanismos", "Agressividade e pacificidade", "O principal traço de expressão: o agressivo confronta, o pacífico cala. Nenhum dos dois muda o valor.", "mechanisms"),
    ("mecanismos", "Assertividade", "O ponto saudável entre os dois: digo o que sinto, sem atacar e sem me calar.", "mechanisms"),
    ("mecanismos", "Propriedade (raiz)", "Ciúme por sentir-se dono: dispara com a autonomia do outro, sem precisar de rival; pede obediência.", "mechanisms"),
    ("mecanismos", "Medo de perder", "Ciúme por antecipação do abandono: dispara com ausência e qualquer terceiro; pede garantia.", "mechanisms"),
    ("mecanismos", "Comparação", "Ciúme por valor próprio baixo: precisa de um rival concreto; pede ser escolhido.", "mechanisms"),
    ("mecanismos", "Escassez", "Ciúme por medo de dividir tempo e atenção: dispara com amigos, trabalho, telas; pede prioridade.", "mechanisms"),
    ("mecanismos", "Trauma de traição", "Hipervigilância ao gatilho exato de uma traição antiga, vivida com outra pessoa. A pessoa de hoje paga por outra.", "mechanisms"),
    ("mecanismos", "Projeção", "Atribuir ao outro o próprio impulso: acusar de sair porque é você que quer sair.", "mechanisms"),
    ("mecanismos", "Roteiro cultural", "O que a cultura ensina a sentir e a encenar: ciúme como prova de amor, por exemplo.", "mechanisms"),
    ("mecanismos", "Ciúme e inveja", "Ciúme é triangular (eu, ela, um terceiro) e teme perder o que tem. Inveja é dupla (eu e quem tem o que eu quero).", "mechanisms"),
    ("mecanismos", "Compersão", "Sentir alegria com a alegria do parceiro com outra pessoa. O inverso do ciúme.", "mechanisms"),
    ("mecanismos", "Custo afundado", "Continuar porque já investiu demais para sair. Próximo do que Rusbult chama de investimento. Segura a pessoa no vínculo sem ser amor.", "mechanisms"),
    ("mecanismos", "Idealização", "Ver mais do que há. Paixão disfarçada de admiração; expectativa alta é a matéria-prima.", "prop:paixao"),
    ("mecanismos", "Limerência", "O estado de obsessão por alguém, com euforia, abstinência e idealização (Tennov). A sombra da Paixão; costuma-se dizer que dura em média de 18 meses a 3 anos, e pode durar mais.", "time"),
    ("mecanismos", "Intermitência", "Sumir e voltar. Reacende a Paixão por ansiedade, não por desejo; pode viciar e corroer a Confiança. A versão tóxica da novidade.", "time"),
    ("mecanismos", "Reforço intermitente", "O mecanismo por trás da intermitência: recompensa imprevisível prende mais do que recompensa constante.", "time"),
    ("mecanismos", "Adaptação hedônica", "A gente se acostuma com o que se repete. É uma das explicações para a Paixão tender a cair.", "time"),
    ("mecanismos", "Autoexpansão", "Fazer coisas novas e estimulantes juntos anda com mais satisfação na relação (Aron). Ser só agradável não basta.", "time"),
    ("mecanismos", "Os quatro cavaleiros", "Crítica, desprezo, defensividade e bloqueio: os quatro padrões que, para Gottman, mais preveem o fim.", "mechanisms"),
    ("mecanismos", "Bloqueio (stonewalling)", "Fechar-se e deixar de responder durante o conflito. A expressão pacífica da raiva.", "mechanisms"),
    ("mecanismos", "Pedidos de atenção (bids)", "Os pequenos gestos que pedem resposta ao longo do dia. Atendê-los é o que, para Gottman, mantém o vínculo.", "time"),
    ("mecanismos", "Efeito halo", "Ler charme, beleza, status e intensidade como sinal de caráter. O falso verde mais caro do amor.", "flags"),
    ("mecanismos", "Red flag, green flag, beige flag", "Sinal de ameaça, sinal de que tende a dar certo, e sinal que não prevê nada mas é tratado como se previsse.", "flags"),
    ("mecanismos", "Falso vermelho", "O trauma pode pintar de vermelho o que é neutro. A flag pode estar no leitor. Medo, ameaça e controle não são falso vermelho.", "flags"),
    ("mecanismos", "Love bombing", "Intensidade enorme na primeira semana: presentes, declarações, presença. Paixão alta com Confiança sem base.", "flags"),
    ("mecanismos", "Gaslighting", "Fazer alguém duvidar da própria memória e percepção. Uma forma de manipulação; linha vermelha no Ficar ou ir?.", "stay"),
    ("mecanismos", "Chantagem emocional", "Usar culpa, medo ou ameaça para obter o que se quer. Manipulação.", "stay"),
    ("mecanismos", "Ghosting", "Sumir sem explicação. A intermitência levada ao fim.", "time"),
    ("mecanismos", "Breadcrumbing", "Dar migalhas de atenção para manter alguém por perto sem compromisso. Reforço intermitente de propósito.", "time"),
    ("mecanismos", "Orbiting", "Sumir da vida de alguém mas continuar observando de longe, em geral pelas redes.", "time"),
    ("mecanismos", "Benching", "Deixar alguém no banco: nem avança nem solta, para ter a opção.", "prop:compromisso"),
    ("mecanismos", "Trauma bonding", "O vínculo que se forma com quem alterna abuso e carinho. Explica por que é tão difícil sair.", "stay"),
    ("mecanismos", "Codependência", "Precisar ser necessário: organizar a própria vida em torno do cuidado de alguém que não cuida de si. Dependência de mão dupla.", "prop:dependencia"),
    ("mecanismos", "Capital social", "O que a pessoa vale no olhar dos outros: prestígio, círculo, sucesso, beleza reconhecida. E quanto disso ela empresta a quem está com ela.", "prop:atracao"),
    ("mecanismos", "Status", "O lugar da pessoa na escala social. Subpropriedade de Atração e raiz de Admiração; pesa na atração de quase todo mundo, em algum grau.", "prop:atracao"),
    ("mecanismos", "Hipergamia", "A tendência a escolher quem está acima na escala social. Descrita como traço humano, não como defeito de alguém.", "prop:atracao"),
    ("mecanismos", "Prova social", "Achar alguém atraente porque outros acham. O valor vem da fila, não da pessoa.", "flags"),
    ("mecanismos", "Parceiro-vitrine", "O troféu: a pessoa escolhida em parte pelo que diz sobre quem a escolheu. Vínculo em público alto com Admiração por orgulho de ser visto.", "selfdiscover"),
    ("mecanismos", "Importância emprestada", "Sentir-se importante por estar com alguém importante. Costuma vir junto de dependência de aprovação no Autoamor.", "selflove"),
    # --- tipos de amor e estruturas
    ("tipos", "Eros", "Atração e Paixão altas. O amor que puxa.", "types"),
    ("tipos", "Philia", "A amizade: Compatibilidade, Confiança e Abertura altas, Atração perto de zero.", "types"),
    ("tipos", "Storge", "O amor de família: Afeto, Compromisso e tempo longo, muitas vezes sem admiração e sem escolha.", "types"),
    ("tipos", "Agape", "Suporte e Afeto altos sem esperar retorno. O amor que dá.", "types"),
    ("tipos", "Ludus", "Atração e convívio leve, Compromisso zero. O amor-jogo.", "types"),
    ("tipos", "Pragma", "Compromisso, Investimento e Compatibilidade com Paixão baixa. O amor que escolhe e constrói.", "types"),
    ("tipos", "Mania", "Paixão, Posse e Dependência altas. O amor que consome.", "types"),
    ("tipos", "Philautia", "O amor-próprio. A mesma régua apontada para dentro: o Autoamor.", "selflove"),
    ("tipos", "Xenia", "A hospitalidade: afeto ao estranho.", "types"),
    ("tipos", "Teoria triangular", "Intimidade, paixão e compromisso (Sternberg) geram oito tipos. A Love Theory é uma versão de maior resolução: dezoito propriedades.", "theories"),
    ("tipos", "Amor consumado", "Intimidade, Paixão e Compromisso altos ao mesmo tempo. Pode ser difícil de manter: o tempo pode mexer num dos três.", "types"),
    ("tipos", "Amor companheiro", "Intimidade, Afeto, Confiança e Compromisso altos com Paixão baixa. O amor de quem ficou.", "types"),
    ("tipos", "Paixão cega", "Paixão alta sem intimidade nem compromisso. A limerência.", "types"),
    ("tipos", "Amor vazio", "Compromisso alto com o resto baixo. Fica-se por decisão, hábito ou dever.", "types"),
    ("tipos", "Amor parassocial", "O amor de fã: Admiração, Paixão e Investimento altos, Reciprocidade zero, intimidade imaginada (Horton e Wohl).", "types"),
    ("tipos", "Platônico", "Intimidade e Compromisso sem atração romântica nem sexual.", "types"),
    ("tipos", "Queerplatônico", "Um vínculo mais forte e mais comprometido do que a amizade comum, sem ser romântico. Nasceu na comunidade arromântica.", "types"),
    ("tipos", "Amor residual", "O que fica de um ex: tempo e nostalgia altos, Compromisso zero, sombras no meio.", "types"),
    ("tipos", "Monogamia", "Exclusividade acordada e, em geral, desejada.", "types"),
    ("tipos", "Monogamish", "Não exatamente a monogamia tradicional: tende a relações fechadas, com alguma flexibilidade combinada. O termo é de Dan Savage.", "types"),
    ("tipos", "Não-monogamia ética", "Qualquer estrutura sem exclusividade em que todos sabem e concordam: relacionamento aberto, poliamor, anarquia relacional.", "types"),
    ("tipos", "Relacionamento aberto", "Um casal que admite outros vínculos, em geral sexuais, com regras combinadas.", "types"),
    ("tipos", "Poliamor", "Mais de um vínculo amoroso ao mesmo tempo, com o conhecimento de todos.", "types"),
    ("tipos", "Anarquia relacional", "Nenhuma hierarquia prévia entre vínculos: cada relação define as próprias regras.", "types"),
    ("tipos", "Metamour", "O parceiro do seu parceiro, com quem você não tem vínculo direto.", "types"),
    ("tipos", "Polycule", "A rede de pessoas ligadas por vínculos poliamorosos.", "types"),
    ("tipos", "NRE (energia de relação nova)", "A euforia do começo de um vínculo, nomeada pela comunidade poliamorosa. A Paixão antes de o tempo agir.", "time"),
    ("tipos", "Situationship", "Um vínculo sem nome e sem acordo: Compromisso indefinido por escolha. O suposto costuma divergir.", "types"),
    ("tipos", "Amizade colorida (friends with benefits)", "Amizade com sexo e sem compromisso romântico acordado.", "types"),
    ("tipos", "Talking stage", "A fase anterior ao vínculo, em que os dois se conhecem sem nada combinado.", "types"),
    ("tipos", "Amor de animal de companhia", "Afeto, Suporte e Confiança altíssimos, Atração zero, Abertura unilateral. Amor pleno pelo modelo.", "types"),
    # --- sexualidade e atração
    ("sexualidade", "Orientação sexual", "Para que lado a atração sexual aponta: hétero, homo, bi, pan, assexual e outras.", "sexuality"),
    ("sexualidade", "Orientação romântica", "Para que lado a atração romântica aponta, separada da sexual: arromântico, birromântico e outras.", "sexuality"),
    ("sexualidade", "Modelo de atração dividida", "A ideia de que atração sexual e romântica são eixos separados. Explica amo mas não desejo e desejo mas não amo.", "sexuality"),
    ("sexualidade", "Bissexual", "Atração por mais de um gênero.", "sexuality"),
    ("sexualidade", "Pansexual", "Atração em que o gênero não é critério. No site, uma marcação à parte da régua, não um ponto dela.", "selfdiscover"),
    ("sexualidade", "Omnissexual", "Atração por todos os gêneros, com o gênero ainda sendo notado. Próximo de pan.", "sexuality"),
    ("sexualidade", "Assexual", "Pouca ou nenhuma atração sexual. Um espectro, não uma caixa.", "sexuality"),
    ("sexualidade", "Gray-A", "A zona cinza do espectro assexual: atração sexual rara ou fraca.", "sexuality"),
    ("sexualidade", "Demissexual", "Atração sexual só depois de um vínculo emocional.", "sexuality"),
    ("sexualidade", "Arromântico", "Pouca ou nenhuma atração romântica. Pessoas arromânticas amam amigos, família, animais.", "sexuality"),
    ("sexualidade", "Aroace", "Arromântico e assexual.", "sexuality"),
    ("sexualidade", "Tipos de atração", "Sexual, romântica, sensual, estética, platônica, intelectual. São as subpropriedades da família Atração.", "prop:atracao"),
    ("sexualidade", "Sapiossexual", "Atração sobretudo pela inteligência. A subpropriedade intelectual da Atração como critério principal.", "prop:atracao"),
    ("sexualidade", "Libido", "Quanto desejo sexual a pessoa sente, em geral. Varia com o tempo, a saúde e a fase; não é defeito.", "selfdiscover"),
    ("sexualidade", "Kink e fetiche", "Práticas e preferências fora do roteiro sexual comum. Consensuais, comuns, subpropriedade de Atração.", "sexuality"),
    ("sexualidade", "Baunilha", "O roteiro sexual comum, sem kink. O presumido da régua de abertura sexual.", "selfdiscover"),
    ("sexualidade", "Identidade de gênero", "Com que gênero a pessoa se identifica: cis, trans, não-binário, fluido. Não é orientação nem expressão.", "selfdiscover"),
    ("sexualidade", "Cisgênero", "Quem se identifica com o gênero designado ao nascer.", "selfdiscover"),
    ("sexualidade", "Transgênero", "Quem se identifica com um gênero diferente do designado ao nascer.", "selfdiscover"),
    ("sexualidade", "Não-binário", "Quem não se identifica só com homem ou só com mulher: fora dos dois, ou entre eles.", "selfdiscover"),
    ("sexualidade", "Gênero fluido", "Identidade que se move no tempo. No site, é a variabilidade da régua, não uma posição.", "selfdiscover"),
    ("sexualidade", "Expressão de gênero", "Como a pessoa se apresenta: roupa, voz, gesto. Separada da identidade e do papel.", "sexuality"),
    ("sexualidade", "Escala de Kinsey", "A régua de 0 (hétero) a 6 (homo) de 1948. A régua de orientação do site é ela em cinco posições.", "theories"),
    ("sexualidade", "Os três sistemas de Fisher", "Desejo, atração romântica e apego como circuitos separados do cérebro, que podem apontar para pessoas diferentes ao mesmo tempo.", "sexuality"),
    ("sexualidade", "Linguagens do amor", "Palavras, tempo, presentes, atos, toque (Chapman). Evidência fraca como teoria; útil como preferência de dar e receber.", "selfdiscover"),
    # --- ficar ou ir
    ("ficar", "Linha vermelha", "O que não entra na balança: violência, ameaça, coerção, traição, mentira compulsiva, manipulação, controle, humilhação. Razões por si.", "stay"),
    ("ficar", "Balança", "Prós e contras, cada um com nota e peso, em porcentagem de cada lado. Nunca um veredito.", "stay"),
    ("ficar", "Nota e peso", "A nota é o que você sente; o peso é quanto isso importa para você. A balança recalcula quando o peso muda.", "stay"),
    ("ficar", "Razões de amor", "Amor, carinho e história, crescemos juntos.", "stay"),
    ("ficar", "Razões de prisão", "Hábito, medo de ficar só, dever, dinheiro, custo afundado, esperança de que mude, medo do que vão dizer, não saber quem eu seria.", "stay"),
    ("ficar", "Razões de responsabilidade", "Filhos. Legítima, e não é de amor nem de prisão.", "stay"),
    ("ficar", "Reparação", "O que acontece depois da quebra: nomear, reconhecer, mudar. Uma traição única só se resolve com reparação real, aceita pelos dois.", "stay"),
("ficar", "Controle coercitivo", "Controlar dinheiro, celular, roupa, com quem fala; isolar de amigos e família. Linha vermelha.", "stay"),
    ("ficar", "Manipulação", "Fazer o outro duvidar de si, chantagem emocional, culpa como arma. Linha vermelha.", "stay"),
]
PAGES["glossary"] = dict(kicker="Glossário", title="Os termos do site, e os de fora", lead="Tudo o que o site nomeia, mais os termos que você vai encontrar por aí sobre o mesmo assunto. Cada um com uma linha e o caminho para a página onde ele vive.",
                         desc="Glossário de The Love Theory: propriedade, valor, retrato, raiz, apego, carência, limerência, compersão, ghosting, poliamor, demissexual e mais.",
                         search="Buscar um termo", none="Nenhum termo com esse texto.", see="ver")
PAGES["theory"]["pages"].append(("glossary", "Glossário", "Todos os termos do site e os relacionados, com uma linha cada."))
PAGES["glossary_link"] = "Glossário"
UI["glossary_none"] = "Nenhum termo com esse texto."

# ---------------------------------------------------------------------------
# Limites (2026-11-27): o que conta como traição, item a item, para descobrir os acordos não ditos
# ---------------------------------------------------------------------------
PATHS["limits"] = "limites.html"
NAV.insert(4, ("limits", "Limites"))
TOOLS.insert(3, dict(key="limits", name="Limites", kicker="O que conta como traição",
                     text="Cem situações, treze grupos, cinco respostas. Descubra os seus limites e, com o par, onde as regras não ditas divergem."))
PAGES["tools"]["limits"] = ("Limites", "O que conta como traição para você, item a item: cem situações em treze grupos. Sozinho, o mapa dos seus limites; a dois, onde as regras não ditas divergem.", None, None)
LIMITS = dict(
    kicker="Limites", title="O que conta como traição?",
    lead=("Muitas regras de uma relação nunca foram ditas: cada um assume por padrão o que pode e o que não pode. E o que é traição para um não é para o outro. "
          "Aqui você responde cem situações, sozinho, e descobre o mapa dos seus limites. Depois manda o link para o par, que responde sem ver as suas respostas; "
          "o cruzamento mostra exatamente onde os limites divergem, do menos ao mais controverso. É o que precisa ser combinado, não deduzido."),
    options=[("NT", "Não é traição"), ("D", "Desrespeito, não traição"), ("DC", "Depende do contexto"), ("T", "Traição"), ("TG", "Traição grave")],
    groups=[("pensamentos", "Pensamentos, atração e comparações"), ("naomono", "Desejos sobre não monogamia"), ("porno", "Pornografia e conteúdo adulto"),
            ("redes", "Interações em redes sociais"), ("sinais", "Sinais de interesse e presentes"), ("emocional", "Intimidade emocional"),
            ("flerte", "Flertes e conversas com duplo sentido"), ("contato", "Contato físico não sexual"), ("encontros", "Encontros e tempo a sós"),
            ("sigilo", "Sigilo e omissões digitais"), ("ex", "Contato com ex-parceiros"), ("sexual", "Contato físico íntimo e sexual"), ("paralelo", "Envolvimento contínuo ou paralelo")],
    items=[
        ("pensamentos", "Sentir atração ou achar outra pessoa muito atraente."), ("pensamentos", "Comparar a aparência do parceiro com a de outra pessoa."),
        ("pensamentos", "Comparar o parceiro sexualmente com outra pessoa."), ("pensamentos", "Ter uma paixão platônica por outra pessoa."),
        ("pensamentos", "Desejar estar em um relacionamento com outra pessoa."), ("pensamentos", "Imaginar como seria namorar outra pessoa."),
        ("pensamentos", "Apaixonar-se por outra pessoa."), ("pensamentos", "Fantasiar sexualmente com outra pessoa."),
        ("pensamentos", "Sonhar que está beijando ou fazendo sexo com outra pessoa."), ("pensamentos", "Masturbar-se pensando em outra pessoa."),
        ("naomono", "Pensar que gostaria de ter um relacionamento liberal."), ("naomono", "Acreditar que seria mais feliz num relacionamento aberto, estando num monogâmico."),
        ("naomono", "Fantasiar sobre uma troca de casais com o parceiro."), ("naomono", "Fantasiar sobre um ménage com o parceiro."),
        ("naomono", "Desejar ter mais de um parceiro amoroso ao mesmo tempo."), ("naomono", "Desejar propor um relacionamento aberto ao parceiro."),
        ("naomono", "Conversar com outras pessoas sobre abrir o relacionamento antes de conversar com o parceiro."), ("naomono", "Pesquisar ou participar de comunidades sobre não monogamia sem contar ao parceiro."),
        ("naomono", "Criar perfil em aplicativos de relacionamento aberto ou swing sem o parceiro saber."), ("naomono", "Frequentar clubes de swing ou eventos de não monogamia sem o parceiro saber."),
        ("porno", "Assistir a filmes pornôs."), ("porno", "Assistir a conteúdo erótico em redes sociais."), ("porno", "Ver fotos ou vídeos de pessoas nuas."),
        ("porno", "Assinar plataformas de conteúdo adulto."), ("porno", "Conversar com criadores de conteúdo adulto."),
        ("redes", "Curtir fotos comuns de alguém por quem sente atração."), ("redes", "Seguir perfis só por atração física."),
        ("redes", "Curtir fotos sensuais de alguém por quem sente atração."), ("redes", "Comentar com elogios em fotos sensuais."),
        ("redes", "Enviar reações ou emojis sugestivos em stories."), ("redes", "Manter perfis anônimos para interagir com outras pessoas sem o parceiro saber."),
        ("sinais", "Dar, receber ou trocar presentes com intenção romântica."), ("sinais", "Conversar com frequência com alguém que demonstrou interesse romântico."),
        ("sinais", "Aceitar um convite para sair sabendo que a outra pessoa tem interesse em você."),
        ("emocional", "Ter muita intimidade com outra pessoa."), ("emocional", "Compartilhar segredos que nem o parceiro conhece."),
        ("emocional", "Conversar diariamente com alguém por quem sente atração."), ("emocional", "Falar mal do parceiro para se aproximar de outra pessoa."),
        ("emocional", "Desabafar sobre problemas do relacionamento com alguém por quem sente atração."), ("emocional", "Desenvolver um vínculo emocional forte com outra pessoa."),
        ("emocional", "Manter um relacionamento emocional intenso só online."), ("emocional", "Dizer eu te amo para outra pessoa, de forma romântica."),
        ("flerte", "Flertar só para aumentar a autoestima."), ("flerte", "Flertar por diversão, sem intenção de ficar."),
        ("flerte", "Continuar interagindo com alguém que flerta com você, sem corresponder nem desencorajar."), ("flerte", "Trocar apelidos carinhosos com outra pessoa."),
        ("flerte", "Esconder do parceiro que alguém está flertando com você."), ("flerte", "Fazer elogios com intenção de seduzir."), ("flerte", "Trocar mensagens com segundas intenções."),
        ("contato", "Dar as mãos."), ("contato", "Abraçar outra pessoa de forma íntima."), ("contato", "Fazer carinho de forma romântica."),
        ("contato", "Dançar de forma sensual com outra pessoa."), ("contato", "Fazer ou receber uma massagem sensual."), ("contato", "Beijar no rosto com intenção romântica."),
        ("encontros", "Sair sozinho com alguém por quem sente atração."), ("encontros", "Viajar sozinho com alguém por quem sente atração."),
        ("encontros", "Dormir na casa de alguém por quem sente atração."), ("encontros", "Marcar um encontro romântico."),
        ("encontros", "Ir a um encontro sabendo que existe interesse entre os dois."), ("encontros", "Esconder esse encontro do parceiro."),
        ("sigilo", "Esconder conversas ou mensagens do parceiro."), ("sigilo", "Apagar mensagens para que o parceiro não veja."),
        ("sigilo", "Mentir sobre onde esteve para esconder contato com outra pessoa."), ("sigilo", "Usar aplicativos de namoro enquanto está num relacionamento."),
        ("sigilo", "Manter um aplicativo de namoro só para olhar."), ("sigilo", "Criar um perfil falso para conversar com outras pessoas."),
        ("sigilo", "Manter um relacionamento secreto na internet."), ("sigilo", "Dizer ou fingir estar solteiro para outra pessoa."),
        ("sigilo", "Omitir, em terapia de casal, informações importantes sobre outro relacionamento."),
        ("ex", "Manter amizade com um ex."), ("ex", "Encontrar um ex sozinho."), ("ex", "Esconder que encontrou um ex."),
        ("ex", "Guardar fotos íntimas de ex-parceiros."), ("ex", "Manter contato frequente com um ex por interesse romântico."),
        ("ex", "Reativar contato com alguém do passado por interesse romântico."), ("ex", "Manter um contatinho como plano B caso o relacionamento termine."),
        ("ex", "Beijar ou fazer sexo com um ex."),
        ("sexual", "Dormir na mesma cama sem relação sexual."), ("sexual", "Dormir abraçado com outra pessoa."), ("sexual", "Ter contato físico íntimo (carícias)."),
        ("sexual", "Beijar na boca."), ("sexual", "Beijar outra pessoa durante um jogo."), ("sexual", "Beijar outra pessoa estando alcoolizado."),
        ("sexual", "Fazer sexo virtual."), ("sexual", "Trocar fotos sensuais."), ("sexual", "Trocar nudes."), ("sexual", "Fazer chamadas de vídeo com teor sexual."),
        ("sexual", "Fazer sexo oral."), ("sexual", "Ter relação sexual."),
        ("paralelo", "Ficar com outra pessoa numa viagem, acreditando que o parceiro nunca vai descobrir."), ("paralelo", "Namorar alguém logo após o término, escondendo que já havia contato durante o relacionamento."),
        ("paralelo", "Ter um relacionamento com um amigo em comum do casal."), ("paralelo", "Ter um relacionamento paralelo."),
        ("paralelo", "Manter um caso extraconjugal por um período."), ("paralelo", "Compartilhar informações financeiras ou fazer planos financeiros com outra pessoa em segredo."),
        ("paralelo", "Fazer sexo a três sem o consentimento prévio do parceiro."), ("paralelo", "Contratar serviços sexuais."),
        ("paralelo", "Ter um filho com outra pessoa durante o relacionamento."), ("paralelo", "Contrair uma IST de outra pessoa e omitir do parceiro."),
    ],
)
assert len(LIMITS["items"]) == 100
UI.update(
    lm_who="Quem responde?", lm_partner="Nome do par (opcional, para o cruzamento)", lm_text="Responda sozinho, pelo que você sente, não pelo que acha que deveria. Não há resposta certa: é o seu limite.",
    lm_legend="As cinco respostas valem para todos os itens.", lm_group_of="Grupo {i} de {n}", lm_see="Ver o mapa dos meus limites",
    lm_kicker="Limites", lm_title="O mapa dos seus limites", lm_answered="{n} de 100 respondidas.",
    lm_strict="Grupos em que você é mais rigoroso: {list}.", lm_lenient="Grupos em que você é mais aberto: {list}.",
    lm_context="Você marcou depende do contexto em {n} situações. São estas que não dá para deduzir: precisam de conversa.", lm_context_none="Você não marcou depende do contexto em nada: seus limites são nítidos.",
    lm_grave="Traição grave para você: {n} situações. As mais fortes: {list}.",
    lm_unspoken="Regras não ditas: tudo o que você marcou como traição e nunca falou em voz alta. Mande o link para o par responder; o cruzamento mostra onde vocês divergem.",
    lm_link_title="Mande este link para o par", lm_link_text="Quem abrir responde sem ver as suas respostas. No fim, o cruzamento aparece no outro aparelho. Para ver também, peça o link de volta.",
    lm_p2_title="{me} já respondeu. Agora é a sua vez.", lm_p2_text="Você responde sem ver as respostas de {me}. O cruzamento aparece no fim.",
    lm_pair_kicker="Limites · {x} e {y}", lm_pair_title="Onde os limites divergem", lm_agree="Vocês coincidem em {p}% das situações (mesma resposta ou vizinha).",
    lm_diverge_title="Para combinar em voz alta", lm_diverge_text="As situações em que a distância entre as respostas é de dois níveis ou mais, do grupo mais controverso para o menos. Cada uma é uma regra não dita.",
    lm_both_context="Os dois marcaram depende do contexto em {n} situações: nem um nem outro tem regra aqui.", lm_one_context="Em {n} situações, um marcou depende do contexto e o outro tem regra firme.",
    lm_none_diverge="Nenhuma divergência de dois níveis ou mais. Os limites de vocês coincidem; o que resta é dizê-los em voz alta mesmo assim.",
    lm_group_agree="Coincidência por grupo", lm_th=("Situação", "{x}", "{y}"), lm_share_btn="Baixar imagem dos limites",
    lm_share_solo="Meus limites: do mais rigoroso ao mais aberto", lm_share_pair="Limites de {x} e {y}: coincidência por grupo", lm_poles=("não é traição", "traição grave"),
    lm_pos=["aberto", "mais aberto", "no meio", "mais rigoroso", "rigoroso"], lm_redo="Refazer", lm_copy="Copiar link", lm_warn="Quem tem o link tem as suas respostas. Mande só para o par.",
    lm_back_me="Ver o meu mapa", lm_vs="{a} × {b}",
)
# (Limites é ferramenta, não página da teoria: fica no menu e na home)

# ---------------------------------------------------------------------------
# Revisão (2026-11-27): itens para animal de companhia nas famílias que pressupunham fala, valores ou mentira
# ---------------------------------------------------------------------------
_A = {p["key"]: p for p in PROPS}
_A["confianca"]["animal"] = dict(quick="Confio em {nome}: sei o que esperar dela, e ela confia em mim.",
    deep=["Sei o que esperar de {nome}.", "{nome} confia em mim: vem, se entrega, descansa perto de mim.", "Perto de {nome} eu me sinto seguro."])
_A["intimidade"]["animal"] = dict(quick="{nome} e eu nos conhecemos: sei do que ela gosta, do que tem medo, como pede as coisas; ela sabe meus hábitos.",
    deep=["Sei do que {nome} gosta, do que tem medo e como pede as coisas.", "{nome} conhece meus hábitos e meus humores.", "Temos uma história que é só nossa."])
_A["abertura"]["animal"] = dict(quick="Com {nome} eu me mostro como sou, e leio o que ela me diz do jeito dela.",
    deep=["Com {nome} eu me permito ser frágil, bobo, inteiro.", "Percebo o que {nome} sente e respondo.", "Depois de uma bronca ou de um susto, a gente volta ao normal rápido."])
_A["compatibilidade"]["animal"] = dict(quick="A vida com {nome} encaixa na minha: ritmo, rotina, espaço, o que eu posso dar.",
    deep=["A rotina de {nome} cabe na minha vida.", "Tenho o espaço, o tempo e os recursos de que {nome} precisa.", "Estar com {nome} é leve: não dá trabalho."])
_A["reciprocidade"]["animal"] = dict(quick="O que sinto por {nome} volta: sinto-me querido por ela, do jeito dela.",
    deep=["Sinto que {nome} me quer bem, do jeito dela.", "O que dou a {nome} e o que recebo me parece equilibrado.", "Não sinto que {nome} me deve nada, nem que eu devo a ela."])

# ---------------------------------------------------------------------------
# Revisão técnica (2026-11-27): privacidade, acessibilidade, descrições curtas
# ---------------------------------------------------------------------------
PATHS["privacy"] = "privacidade.html"
DESCRIPTION = "Um mapa de como amamos: 18 propriedades do amor, testes para medir o que você sente, a dois e por si, e um glossário. Tudo fica no seu aparelho."
PAGES["tools"]["stay"] = (PAGES["tools"]["stay"][0], "Devo ficar com essa pessoa? Linhas vermelhas fora da balança, prós e contras com pesos que você ajusta, e razões de amor ou de prisão.", None, None)
PAGES["time"]["desc"] = "Por que a paixão cai com o tempo, o que pode crescer no lugar dela e o que sustenta a vontade de estar junto."
PAGES["about_page"]["kicker"] = "The Love Theory"
PAGES["about_page"]["privacy_short"] = "Nada do que você responde sai do seu aparelho: não há conta, não há servidor que receba respostas, não há cookies."
PAGES["about_page"]["privacy_more"] = "Ler a política de privacidade completa"
PAGES.update(skip="Pular para o conteúdo", home_aria="The Love Theory, início", lang_aria="Read in English", copyright="© 2026 BiblioVerse",
             og_alt="The Love Theory: olhe para quem você mantém por perto. É você que está ali.", theory_pages="Páginas da teoria",
             mech_chain_title="A cadeia", sex_items_title="Termos e conceitos", nf_desc="Página não encontrada.", privacy_link="Privacidade")
PRIVACY = dict(
    kicker="Privacidade", title="Política de privacidade",
    lead="The Love Theory não coleta, não guarda e não recebe as suas respostas. Esta página diz, com precisão, o que acontece com cada dado.",
    sections=[
        ("O que você responde", ["Tudo o que você responde nas ferramentas (Escala do Amor, retratos, Teste de Casal, Limites, Manter a Chama, Antes de Partir: Amor, Antes de Partir: Sexo, Mitologia Sexual, Autoamor, Autodescoberta, Ficar ou ir?, Minhas flags) é processado no seu navegador e guardado no armazenamento local do seu aparelho. Nada disso é enviado a um servidor nosso, porque não temos servidor que receba respostas.",
                                 "Essas respostas podem incluir dados sensíveis, como orientação sexual, vida sexual e detalhes de relacionamentos. Justamente por isso, o site foi construído para nunca recebê-los."], []),
        ("Os links dos testes a dois (Teste de Casal, Limites, Manter a Chama e as duas listas Antes de Partir)", ["Para comparar respostas a dois, o site coloca as respostas dentro do próprio link, depois do sinal #. Essa parte do endereço não é enviada ao servidor quando a página abre.",
                                                     "Quem tem o link tem as respostas. Mande só para a pessoa certa, e lembre que aplicativos de mensagem guardam os links enviados."], []),
        ("Como apagar", ["Use o botão de apagar em Meus retratos e, no Ficar ou ir?, o botão que apaga o teste salvo, no começo e no resultado. Para o resto, limpe os dados deste site nas configurações do navegador. Não existe cópia do nosso lado para apagar."], []),
        ("O que a página carrega de terceiros", ["Hospedagem: o site é servido pelo GitHub Pages, que, como qualquer servidor, registra o endereço IP de quem acessa, para segurança e operação.",
                                               "Fontes: as fontes vêm do Google Fonts; ao abrir a página, o seu navegador pede as fontes ao Google, que recebe o seu endereço IP.",
                                               "Barra da BiblioVerse: a barra do topo é carregada de biblioverse.org, outro site da mesma iniciativa, e não coleta dados pessoais."],
         [("Privacidade do GitHub", "https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement"), ("Privacidade do Google Fonts", "https://developers.google.com/fonts/faq/privacy")]),
        ("Estatísticas", ["@analytics"], []),
        ("Cookies", ["O site não usa cookies."], []),
        ("Para quem é", ["O conteúdo trata de relacionamentos e sexualidade e foi pensado para adultos.",
                         "O site não é diagnóstico, terapia nem aconselhamento profissional. Em situação de violência ou risco, procure os canais de ajuda indicados no aviso completo, na página Sobre, ou os serviços de emergência do seu país."], []),
        ("Quem somos e mudanças", ["The Love Theory é um projeto da BiblioVerse. Se esta política mudar, a data abaixo muda junto."], [("BiblioVerse", "https://biblioverse.org")]),
    ],
    analytics_on="O site usa a Cloudflare Web Analytics, que conta visitas sem cookies, sem identificar pessoas e sem rastrear você entre sites.",
    analytics_off="O site não usa ferramenta de análise de visitas.",
    updated="Atualizada em 27 de novembro de 2026.",
    desc="O que acontece com cada dado no The Love Theory: as respostas ficam no seu aparelho, sem conta, sem servidor e sem cookies.",
)

# ---------------------------------------------------------------------------
# Introdução da página da Teoria (2026-11-27)
# ---------------------------------------------------------------------------
PAGES["theory"]["intro_title"] = "O que é a teoria do amor"
PAGES["theory"]["method_title"] = "O método em quatro passos"
PAGES["theory"]["intro"] = [
    "Pense no que você sente por um amigo de infância, por alguém que você deseja, pela sua mãe, por um ídolo, pelo seu cachorro. Tudo isso recebe o mesmo nome, amor, e nada disso é a mesma coisa. A palavra esconde a mistura, e é por isso que tanta conversa sobre amor anda em círculos.",
    "Em vez de perguntar se você ama alguém, a teoria pergunta o que você sente por essa pessoa, parte por parte. Ela abre o amor em dezoito propriedades, como admiração, afeto, atração, confiança, posse, abertura e liberdade, e mede cada uma de 0 a 10. O resultado é um retrato: o desenho do que você sente por alguém, naquele momento.",
    "Três ideias sustentam o resto. A primeira: as propriedades são independentes. Dá para amar sem admirar, confiar sem desejar, investir muito em quem retribui pouco, e nenhuma dessas combinações é um amor incompleto. A segunda: tudo muda. O retrato é datado, e comparar retratos no tempo faz parte do método. A terceira: o mesmo valor pode ter raízes diferentes. Ciúme por medo de perder e ciúme por se sentir dono marcam igual numa escala, mas pedem conversas opostas; por isso a teoria olha também de onde cada valor vem e como ele aparece para o outro.",
    "Daí vem a tese por trás do site: dizemos quem somos pelas pessoas que mantemos por perto. Quando você compara os retratos de várias pessoas, o que se repete diz menos sobre elas e mais sobre você: o que você busca, o que você aceita, o que você não suporta.",
    "A teoria conversa com o que já foi pensado sobre o amor, da teoria triangular de Sternberg ao apego de Bowlby e aos estudos de Gottman com casais, e amplia esses modelos em vez de substituí-los. Onde a evidência é fraca, o site diz. Ela não é diagnóstico nem terapia: é uma linguagem para você entender o jeito como ama, e para conversar sobre ele.",
    "Por onde ler: comece pelo modelo, que apresenta o vocabulário; siga pelas dezoito propriedades, uma a uma; os mecanismos e os moduladores explicam de onde os valores vêm; o tempo, as flags e os tipos de amor mostram o que acontece com eles na vida real.",
]

# ---------------------------------------------------------------------------
# Listas (2026-11-27): Manter a Chama, Antes de Partir: Amor, Antes de Partir: Sexo (as duas bucket lists; nome PT desde 2026-11-28).
# Três ferramentas com o mesmo motor (app.js: lists). A ORDEM dos itens é o formato do link e do que fica salvo:
# item novo entra no FIM do grupo... e mesmo assim muda o comprimento, então subir "v" ao mexer nos itens.
# Respostas: índice 0 = não, 1 = talvez, 2 = quero, 3 = já faço / já vivi.
# ---------------------------------------------------------------------------
PATHS["spark"] = "manter-a-chama.html"
PATHS["lovelist"] = "antes-de-partir-amor.html"
PATHS["sexlist"] = "antes-de-partir-sexo.html"
NAV = [("home", "Início"), ("theory", "Teoria"), ("scale", "Escala"), ("couple", "Casal"), ("limits", "Limites"), ("spark", "Chama"),
       ("lovelist", "Antes de Partir: Amor"), ("sexlist", "Antes de Partir: Sexo"), ("selflove", "Autoamor"), ("selfdiscover", "Descoberta"),
       ("stay", "Ficar ou ir?"), ("portraits", "Retratos")]
TOOLS.insert(4, dict(key="spark", name="Manter a Chama", kicker="Keep the Spark",
                     text="Propostas para o amor continuar bom e quente: coisas para fazer juntos, novidades na cama e experiências além do casal. O cruzamento mostra só o que os dois querem."))
TOOLS.insert(5, dict(key="lovelist", name="Antes de Partir: Amor", kicker="Lista de desejos",
                     text="O amor que você quer viver e as coisas para viver a dois: o que já viveu, o que quer, o que não é para você."))
TOOLS.insert(6, dict(key="sexlist", name="Antes de Partir: Sexo", kicker="Lista de desejos · 18+",
                     text="Práticas, posições, ocasiões e lugares: o que você já viveu, o que quer viver e o que não é para você. Sozinho ou cruzado com o par."))
PAGES["tools_title"] = "Dez ferramentas"
PAGES["tools"]["spark"] = ("Manter a Chama", "Teste para casais manterem o amor bom e quente: atividades, novidades na cama e além do casal. Cada um responde sozinho e só aparece o que os dois querem.", "Manter a Chama: teste para casais", None)
PAGES["tools"]["lovelist"] = ("Antes de Partir: Amor", "A lista do amor que você quer viver antes de partir: o relacionamento que busca e as experiências a dois, dos gestos aos grandes marcos.", "Antes de Partir: Amor, 93 coisas para viver", None)
PAGES["tools"]["sexlist"] = ("Antes de Partir: Sexo", "A lista do sexo que você quer viver antes de partir, para adultos: práticas, posições, ocasiões e lugares. O que já viveu, o que quer e o que não é para você.", "Antes de Partir: Sexo, 165 itens (18+)", None)
PAGES["lists_how"] = "Como funciona"
PAGES["lists_inside"] = "O que tem dentro"
PAGES["lists_items"] = "{n} itens"
PAGES["adult_tag"] = "18+"
HOME["adult"] = "Site para adultos: fala de relacionamento e de sexo, e não é recomendado para menores de 18 anos."

_OPT_BUCKET = [("N", "Não é para mim"), ("T", "Talvez"), ("Q", "Quero viver"), ("V", "Já vivi")]

LISTS = dict(
    # ------------------------------------------------------------------ Manter a Chama
    spark=dict(
        v=2, adult=True, bar="yes", pick=True,
        kicker="Manter a Chama", title="O que vamos fazer para o amor continuar bom?",
        lead=("O tempo gasta a novidade, e é a novidade que alimenta a paixão. O que mantém um amor bom e quente quase nunca é sorte: é o que os dois fazem de propósito. "
              "Aqui estão {n} propostas em três partes: coisas para fazer juntos, novidades na cama entre vocês dois e experiências que vão além do casal. "
              "Cada um responde sozinho, sem ver a resposta do outro, e o cruzamento mostra só o que os dois querem. O que um não quer não aparece para ninguém."),
        options=[("N", "Não é para mim"), ("T", "Talvez, quero conversar"), ("Q", "Quero"), ("J", "Já fazemos e quero manter")],
        how=[("Cada um responde sozinho", "Você escolhe as partes que quer abrir e marca, proposta por proposta: não é para mim, talvez, quero, ou já fazemos e quero manter. Dá para pular o que quiser."),
             ("O link vai para o par", "As suas respostas viajam dentro do link, sem servidor e sem conta. O par abre, responde sem ver as suas e manda o link de volta."),
             ("Só aparece o que coincide", "O resultado mostra o que os dois querem, o que já é de vocês e o que vale uma conversa. O que um dos dois recusou fica de fora, e ninguém precisa se explicar.")],
        notes=["Não há resposta certa, e nenhuma proposta é etapa obrigatória de um amor bom. Responda pelo que você quer, não pelo que acha que o par espera.",
               "Um sim dado para agradar é um não. Talvez quer dizer conversa, não promessa.",
               "A parte além do casal só faz sentido se os dois quiserem de verdade. Insistir depois de um não é pressão, e pressão é bandeira vermelha."],
        sections=[
            dict(id="juntos", title="Coisas para fazer juntos", lead="Atividades, viagens, comida, jogos, projetos, rituais. O que tira a relação do piloto automático.", adult=False, default=True, groups=[
                dict(id="corpo", title="Corpo e movimento", items=[
                    "Treinar juntos na academia.", "Correr ou caminhar juntos de manhã.", "Fazer aula de dança a dois.", "Praticar um esporte juntos (tênis, vôlei de praia, escalada).",
                    "Fazer yoga ou alongamento a dois.", "Fazer uma trilha.", "Pedalar juntos.", "Aprender uma luta ou defesa pessoal juntos.",
                    "Treinar para uma prova juntos (corrida, travessia, caminhada longa).", "Nadar, surfar ou remar juntos."]),
                dict(id="viagem", title="Viagens e aventura", items=[
                    "Viajar um fim de semana sem roteiro.", "Conhecer um país em que nenhum dos dois esteve.", "Fazer uma viagem de carro, parando onde der vontade.", "Acampar.",
                    "Passar um dia de turista na própria cidade.", "Viagem surpresa: um planeja, o outro só descobre o destino no dia.", "Ver o nascer do sol num lugar bonito.",
                    "Fazer algo que dá frio na barriga (parapente, mergulho, tirolesa).", "Passar uma noite num hotel da própria cidade.", "Voltar ao lugar do primeiro encontro.",
                    "Viajar com amigos ou com outro casal.", "Fazer uma viagem longa, de um mês ou mais."]),
                dict(id="comida", title="Comida e bebida", items=[
                    "Cozinhar juntos uma receita nova.", "Jantar num restaurante de uma culinária que nunca provaram.", "Fazer um curso de culinária juntos.", "Fazer um piquenique.",
                    "Fazer uma degustação (vinho, café, cerveja, chocolate).", "Café da manhã na cama.", "Jantar à luz de velas em casa, com o celular longe.",
                    "Um cozinha para o outro o prato preferido.", "Eleger um restaurante que é só de vocês.", "Ir à feira ou ao mercado juntos, sem pressa."]),
                dict(id="jogos", title="Jogos e diversão", items=[
                    "Noite de jogos de tabuleiro ou de cartas.", "Jogar videogame juntos.", "Jogo de perguntas para casais.", "Karaokê.", "Parque de diversões.",
                    "Boliche, sinuca ou fliperama.", "Sala de escape.", "Maratonar uma série escolhida pelos dois.", "Competição boba com aposta: quem perde paga o jantar.",
                    "Montar um quebra-cabeça ou um Lego grande."]),
                dict(id="cultura", title="Cultura e aprender", items=[
                    "Ir a um show ou a um festival.", "Ir ao cinema, ao teatro ou a um stand-up.", "Visitar um museu ou uma exposição.", "Ler o mesmo livro e conversar sobre ele.",
                    "Aprender um idioma juntos.", "Fazer um curso juntos (cerâmica, fotografia, mixologia).", "Aprender um instrumento, ou tocar e cantar juntos.",
                    "Ver um documentário e discutir depois.", "Ir a um jogo ou evento esportivo.", "Trocar playlists e ouvir a do outro inteira."]),
                dict(id="social", title="Vida social", items=[
                    "Receber amigos em casa.", "Sair com outros casais.", "Ir a uma festa e dançar a noite toda.", "Conhecer melhor os amigos um do outro.",
                    "Fazer novos amigos juntos (grupo, clube, comunidade).", "Fazer trabalho voluntário juntos.", "Um encontro de família leve, sem obrigação.",
                    "Uma noite cada um com os seus amigos, e contar tudo depois."]),
                dict(id="casa", title="Casa, compras e projetos", items=[
                    "Redecorar um cômodo.", "Comprar juntos algo que os dois querem para a casa.", "Cuidar de plantas ou de uma horta.", "Cuidar juntos de um animal, ou adotar com responsabilidade, para a vida toda dele.",
                    "Tocar um projeto em comum (canal, negócio, obra, coleção).", "Dia de faxina com música alta.", "Planejar as finanças e um objetivo em comum.",
                    "Escolher e comprar roupa um para o outro.", "Montar um álbum com as melhores fotos.", "Fazer um quadro de sonhos do casal."]),
                dict(id="romance", title="Romance e rituais", items=[
                    "Ter um encontro marcado toda semana.", "Escrever uma carta à mão.", "Fazer uma surpresa sem data especial.", "Dançar na sala.", "Tomar banho juntos.",
                    "Fazer massagem um no outro.", "Ver o pôr do sol.", "Refazer o primeiro encontro.", "Passar um dia inteiro sem celular.", "Uma tarde na cama sem fazer nada.",
                    "Elogiar em voz alta, todo dia, por uma semana.", "Fazer um ensaio fotográfico juntos.", "Comemorar datas que são só de vocês.", "Dia de spa a dois."]),
                dict(id="conversa", title="Conversa e futuro", items=[
                    "Conversa mensal sobre a relação: o que está bom, o que mudar.", "Fazer juntos outro teste deste site e comparar.", "Responder juntos uma lista de perguntas profundas.",
                    "Planejar os próximos cinco anos.", "Escrever a lista de sonhos do casal.", "Contar um ao outro uma coisa que nunca contou.",
                    "Terapia de casal como manutenção, não só como emergência.", "Rever os combinados da relação e dizer em voz alta os que nunca foram ditos."]),
            ]),
            dict(id="cama", title="Novidades na cama, entre vocês dois", lead="Experiências sexuais novas só do casal: clima, conversa, sentidos, jeitos, papéis. Tudo combinado, tudo reversível.", adult=True, default=True, groups=[
                dict(id="clima", title="Clima e cenário", items=[
                    "Marcar um encontro para o sexo, com hora e sem pressa.", "Sexo em outro cômodo da casa.", "Uma noite de motel ou de hotel.", "Banho ou banheira a dois.",
                    "Luz baixa, velas e uma playlist escolhida.", "Sexo de manhã, ou num horário fora do hábito.", "Uma rapidinha sem planejamento.", "Uma noite inteira sem pressa.",
                    "Lingerie ou roupa escolhida para a ocasião.", "Um fim de semana fora só para isso.", "Ir juntos a um sex shop."]),
                dict(id="provocacao", title="Provocação e conversa", items=[
                    "Mandar mensagens provocantes durante o dia.", "Trocar nudes entre vocês.", "Sexo por telefone ou por vídeo quando estão longe.", "Contar uma fantasia ao outro.",
                    "Dizer em voz alta do que gosta e do que não gosta.", "Falar sacanagem durante o sexo.", "Ler um conto erótico juntos.", "Assistir juntos a um filme erótico ou pornô.",
                    "Jogar um jogo erótico de dados ou de cartas.", "Mostrar um ao outro como gosta de ser tocado."]),
                dict(id="sentidos", title="Sentidos e brinquedos", items=[
                    "Massagem sensual com óleo.", "Venda nos olhos.", "Gelo, calor ou lubrificante de temperatura.", "Usar um vibrador a dois.", "Comprar um brinquedo novo para os dois.",
                    "Anel peniano, plug ou outro brinquedo.", "Comida na brincadeira (chantilly, chocolate, frutas).", "Sexo em frente ao espelho.", "Lubrificante com sabor.",
                    "Brinquedo com controle remoto, usado fora de casa, só vocês sabendo."]),
                dict(id="jeitos", title="Jeitos novos", items=[
                    "Experimentar uma posição nova.", "Uma posição nova por semana, durante um mês.", "Trocar quem toma a iniciativa.", "Sexo bem devagar, de olhos nos olhos.",
                    "Uma noite só de preliminares, sem penetração.", "Sexo oral demorado, um de cada vez.", "Masturbação mútua, ou um assistindo o outro.", "Sexo anal.",
                    "Inversão de papéis na penetração (pegging).", "Meia nove.", "Segurar o orgasmo e recomeçar várias vezes (edging).", "Sexo fora da cama: em pé, na cadeira, no chão, no sofá.",
                    "Sexo tântrico: respiração, lentidão, sem meta."]),
                dict(id="papeis", title="Papéis e fantasia", note="Tudo aqui é combinado antes, com palavra de segurança, e para na hora em que um dos dois pedir.", items=[
                    "Fazer um striptease para o outro.", "Fazer um lap dance.", "Usar fantasias e encenar personagens.", "Fingir que são desconhecidos se conhecendo num bar.",
                    "Por uma noite, um manda e o outro obedece, com palavra de segurança.", "Algemas ou amarrar com lenço.", "Tapas combinados.", "Puxar o cabelo, pegada mais forte.",
                    "Dominação e submissão leve.", "Um dia em que um decide tudo, do cardápio ao sexo.", "Realizar uma fantasia que um dos dois contou."]),
                dict(id="registro", title="Registro e lugares", note="Foto e vídeo só com o sim dos dois, guardados com cuidado e apagados quando um pedir. Fora de casa, só onde ninguém que não consentiu possa ver ou ouvir: expor outras pessoas é crime em muitos países.", items=[
                    "Tirar fotos sensuais um do outro, guardadas só com vocês.", "Gravar um vídeo só para vocês.", "Fazer um ensaio fotográfico sensual.",
                    "Sexo no carro, num lugar isolado.", "Sexo ao ar livre, num lugar onde ninguém vai ver.", "Sexo na varanda, à noite, sem plateia.",
                    "Sexo na piscina ou no mar, sozinhos.", "Sexo numa barraca de acampar."]),
            ]),
            dict(id="alem", title="Além do casal", lead=("Experiências que envolvem outras pessoas ou outros ambientes. Para alguns casais é combustível; para outros, é o fim. "
                                                        "Nada aqui é recomendação. Só abra esta parte se os dois toparem olhar, e combine antes o que cada resposta significa."), adult=True, default=False, groups=[
                dict(id="olhar", title="Olhar e ser olhado", items=[
                    "Ir juntos a uma casa de striptease.", "Ir a um show erótico ou burlesco.", "Ir a uma praia de nudismo ou a um espaço naturista.",
                    "Ir a uma casa de swing só para conhecer e olhar.", "Ir a uma festa liberal ou fetichista só para conhecer.", "Transar numa casa de swing, só os dois, com gente por perto.",
                    "Assistir a outro casal, com o consentimento de todos.", "Deixar outro casal ou outra pessoa assistir vocês.", "Uma massagem tântrica com profissional, a dois."]),
                dict(id="flerte", title="Flerte e fantasia com terceiros", note="Quem entra na história é uma pessoa, não um acessório: precisa saber que existe um casal e um combinado, e querer participar.", items=[
                    "Contar um ao outro por quem sente atração.", "Fantasiar em voz alta com uma terceira pessoa, sem realizar.", "Flertar com outras pessoas na frente do par, sem enganar ninguém.",
                    "Dançar com outras pessoas numa festa.", "Beijar outra pessoa na frente do par.", "Criar juntos um perfil de casal num aplicativo, dizendo a verdade sobre o que procuram.",
                    "Conversar juntos, por mensagem, com outro casal ou outra pessoa."]),
                dict(id="gente", title="Com mais gente", note="Vale o consentimento de todos, inclusive de quem chega: camisinha, exames em dia e limites combinados antes. Qualquer pessoa pode parar a qualquer momento.", items=[
                    "Ménage com mais uma mulher.", "Ménage com mais um homem.", "Sexo no mesmo ambiente que outro casal, sem troca.",
                    "Troca de casais só com beijos e toques (soft swing).", "Troca de casais completa.", "Sexo em grupo.", "Um assiste enquanto o outro fica com outra pessoa.",
                    "Repetir com alguém com quem já deu certo."]),
                dict(id="acordos", title="Acordos abertos", note="Acordo aberto não dispensa cuidado: proteção com outras pessoas, exames em dia e honestidade com quem entra. A saúde do par nunca fica em segredo.", items=[
                    "Um passe livre combinado, uma única vez.", "Passe livre em viagens.", "Abrir a relação só para encontros sexuais, com regras.",
                    "Só juntos: com outras pessoas apenas quando os dois estão presentes.", "Cada um pode ficar com outras pessoas e conta depois.",
                    "Cada um pode, e ninguém pergunta nem conta.", "Quase monogamia: exclusividade com exceções combinadas (monogamish).",
                    "Vínculos afetivos com mais de uma pessoa (poliamor).", "Combinar que qualquer um dos dois pode pedir para fechar de novo, sem discussão."]),
            ]),
        ],
        t=dict(
            see="Ver as minhas vontades", solo_title="As suas vontades", bar_title="Quanto você topa, por grupo",
            want_title="O que você quer experimentar", maybe_title="Os seus talvez", done_title="O que já fazem e você quer manter",
            want_empty="Você não marcou nenhum quero. Olhe os talvez: é ali que a conversa começa.",
            link_title="Mande este link para o par", link_text="Quem abrir responde sem ver as suas respostas. No fim, o cruzamento aparece no outro aparelho. Para ver também, peça o link de volta.",
            pair_title="O que os dois querem", pair_sum="{go} propostas que os dois querem, {keep} que já são de vocês e {talk} para conversar.",
            go_title="Os dois querem", go_text="Novidades em que os dois marcaram quero. Falta só marcar a data.",
            keep_title="Já é de vocês", keep_text="Os dois marcaram que já fazem e querem manter. Não deixem sumir.",
            talk_title="Para conversar", talk_text="Pelo menos um marcou talvez, e ninguém recusou. Talvez não é sim: conversem sem pressa e sem pressão.",
            hidden="{n} propostas ficaram de fora porque pelo menos um dos dois não quer. Elas não aparecem, e ninguém precisa se explicar.",
            none_go="Nenhum quero coincidiu ainda. Olhem a lista para conversar: costuma ser por ali que começa.",
            tag3="{n} marcou que já fazem", pick_btn="Sortear uma ideia", pick_title="A ideia sorteada",
            share_btn="Baixar imagem", share_solo="Minhas vontades para manter a chama", share_pair="{x} e {y}: o que os dois querem", line_solo="Quero: {q}. Já fazemos: {d}. Talvez: {t}.",
        ),
    ),
    # ------------------------------------------------------------------ Antes de Partir: Amor
    lovelist=dict(
        v=2, adult=False, bar="done", pick=False,
        kicker="Antes de Partir: Amor", title="O amor que eu quero viver",
        lead=("Antes de partir é a lista do que se quer viver antes que a vida passe. Esta é a do amor, em duas partes: o relacionamento que você quer ter, "
              "com aquilo que você quer encontrar em alguém e oferecer de volta, e as coisas para viver a dois, dos gestos pequenos aos grandes marcos. "
              "São {n} itens. Marque o que já viveu, o que quer viver e o que não é para você. O que sobra marcado como quero é a sua lista."),
        options=[("N", "Não é para mim"), ("T", "Talvez"), ("Q", "Quero viver"), ("V", "Já vivo ou já vivi")],
        how=[("Você marca item por item", "Não é para mim, talvez, quero viver, ou já vivo ou já vivi. Não existe resposta certa, e a lista de ninguém precisa ser igual à sua."),
             ("A sua lista fica guardada", "As respostas ficam só no seu aparelho. Volte quando quiser para riscar o que viveu e acrescentar o que passou a querer."),
             ("A dois, se você quiser", "Mande o link para o par. O cruzamento mostra o que os dois querem viver; o que um não quer fica de fora.")],
        notes=["Cada frase da primeira parte vale nos dois sentidos: é o que você quer encontrar em alguém e o que se dispõe a ser para essa pessoa.",
               "Uma lista de desejos não é uma lista de exigências. Ninguém cumpre todos os itens, e um amor bom não precisa de todos."],
        sections=[
            dict(id="relacao", title="O relacionamento que eu quero", lead="O que você quer encontrar em alguém e ser para essa pessoa.", adult=False, default=True, groups=[
                dict(id="amizade", title="Amizade e abertura", items=[
                    "Ter no meu amor também a minha melhor amizade.", "Poder falar de tudo: sentimento, bobagem e filosofia.", "Ser eu mesmo sem medo de ser julgado.",
                    "Ter um confidente, com diálogo sempre aberto para melhorarmos como par.", "Resolver as divergências de forma construtiva, sem guerra.",
                    "Ter liberdade para discordar e respeitar as diferenças que são toleráveis.", "Rir juntos todos os dias."]),
                dict(id="admiracao", title="Admiração e crescimento", items=[
                    "Admirar a pessoa como pessoa, não só como par.", "Sentir admiração, atração e paixão, e despertar o mesmo.", "Viver com alguém a minha melhor versão, madura e cheia de amor.",
                    "Crescer juntos: ter grandes planos, um apoiando o sonho do outro.", "Apoiar o trabalho um do outro e incentivar o crescimento.",
                    "Ter mente aberta para viver experiências novas que sejam boas para os dois.", "Cuidar da saúde física e mental, e incentivar um ao outro a cuidar.",
                    "Não desperdiçar o nosso potencial juntos: não deixar de lado, não deixar para depois."]),
                dict(id="presenca", title="Presença e cuidado", items=[
                    "Passar tempo de qualidade sempre que der, com carinho todos os dias.", "Estar junto nos momentos importantes e comemorar as vitórias um do outro.",
                    "Ser porto seguro nos momentos difíceis, e ter um.", "Ajudar e ser ajudado nas decisões importantes.", "Não abandonar na doença, e não ser abandonado.",
                    "Dar valor enquanto estamos juntos, não só depois de perder.", "Tratar sempre com carinho, educação e respeito.",
                    "Criar experiências e sair da rotina, com o esforço que manter a chama pede."]),
                dict(id="confianca", title="Confiança e acordos", items=[
                    "Confiar e ser digno de confiança.", "Prometer só o que vou cumprir, e receber o mesmo.", "Nunca quebrar os nossos combinados.",
                    "Ter valores alinhados no que importa para nós.", "Olhar o caráter, não a fama, o dinheiro ou a influência.",
                    "Enxergar a essência além da aparência, e ser visto assim."]),
                dict(id="igualdade", title="Igualdade e liberdade", items=[
                    "Ver e ser visto como igual.", "Dividir decisões e responsabilidades com equilíbrio, e com equidade quando for preciso.",
                    "Priorizar a vontade do outro, às vezes, como ato de amor.", "Ceder quando for preciso e receber o mesmo de volta.",
                    "Respeitar a vontade de ficar sozinho, dos dois lados.", "Oferecer muito e receber muito: vontade e reciprocidade."]),
                dict(id="mundo", title="Nós e o mundo", items=[
                    "Construir laços com amigos e família que respeitem e fortaleçam a relação.", "Ficar do lado um do outro diante de quem nos julga ou quer o nosso mal, sem nos afastar de quem nos quer bem.",
                    "Defender um ao outro dos tabus e dos maus olhados.", "Ter orgulho de apresentar um ao outro ao mundo."]),
            ]),
            dict(id="viver", title="Coisas para viver a dois", lead="Gestos, memórias, aventuras, marcos e o dia a dia.", adult=False, default=True, groups=[
                dict(id="gestos", title="Gestos", items=[
                    "Escrever uma carta de amor à mão.", "Escrever uma poesia ou uma música para quem eu amo.", "Receber uma carta, uma poesia ou uma música.",
                    "Fazer uma grande surpresa (festa, viagem, visita inesperada).", "Fazer uma declaração em público.", "Dar um presente feito por mim.",
                    "Preparar um jantar completo, da entrada à sobremesa.", "Levar café da manhã na cama.", "Dançar uma música lenta na sala.", "Dizer eu te amo primeiro."]),
                dict(id="memorias", title="Memórias", items=[
                    "Fazer um álbum com as nossas melhores fotos.", "Fazer um ensaio fotográfico juntos.", "Montar uma cápsula do tempo para abrir daqui a dez anos.",
                    "Ter uma música que é nossa.", "Ter um lugar que é nosso.", "Manter um caderno do casal.", "Fazer uma tatuagem que só nós dois entendemos.",
                    "Plantar uma árvore juntos.", "Guardar ingressos e lembranças numa caixa.", "Gravar um vídeo para nós dois no futuro."]),
                dict(id="aventuras", title="Aventuras", items=[
                    "Viajar juntos pela primeira vez.", "Conhecer outro país juntos.", "Ver juntos algo que nenhum dos dois viu (a neve, uma aurora, o deserto).",
                    "Fazer uma viagem de carro sem destino fechado.", "Beijar na chuva.", "Beijar à meia-noite na virada do ano.", "Passar a noite em claro conversando e ver o sol nascer.",
                    "Dormir sob as estrelas.", "Ver juntos o show da banda preferida de um dos dois.", "Tomar banho de mar à noite.", "Andar de roda-gigante ou de balão.",
                    "Fazer uma loucura boa de improviso, como viajar no dia seguinte."]),
                dict(id="marcos", title="Marcos", items=[
                    "Apresentar à família e conhecer a família.", "Morar juntos.", "Adotar um animal juntos, para a vida toda dele.", "Pedir ou ser pedido em casamento.",
                    "Casar, ou celebrar a união do nosso jeito.", "Viver uma lua de mel.", "Ter ou criar filhos.", "Comprar ou montar uma casa.",
                    "Abrir um projeto ou um negócio juntos.", "Comemorar um ano, dez anos, vinte e cinco anos.", "Renovar os votos.", "Envelhecer juntos."]),
                dict(id="dia", title="Dia a dia", items=[
                    "Ter rituais só nossos, como o café de domingo.", "Cuidar de quem eu amo na doença, e ser cuidado.", "Atravessar uma crise juntos e sair mais fortes.",
                    "Pedir desculpa de verdade e perdoar de verdade.", "Passar um dia inteiro na cama.", "Cozinhar juntos como hábito.", "Ter apelidos e piadas internas.",
                    "Viver um silêncio confortável.", "Aprender algo novo juntos.", "Ficar amigo dos amigos um do outro."]),
            ]),
        ],
        t=dict(
            see="Ver a minha lista", solo_title="A sua lista do amor", bar_title="Quanto você já viveu, por grupo",
            want_title="O que você quer viver", maybe_title="Os seus talvez", done_title="O que você já vive ou já viveu",
            want_empty="Você não marcou nenhum quero viver. Ou já viveu muito, ou vale olhar os talvez.",
            link_title="Compare com o par", link_text="Mande este link. Quem abrir responde sem ver as suas respostas, e o cruzamento mostra o que os dois querem viver.",
            pair_title="A lista de vocês dois", pair_sum="{go} coisas que os dois querem viver, {keep} que os dois já viveram e {talk} para conversar.",
            go_title="Os dois querem viver", go_text="A lista do casal. Quando um já viveu, pode mostrar o caminho.",
            keep_title="Os dois já viveram", keep_text="O que os dois já viveram, juntos ou cada um na sua história.",
            talk_title="Para conversar", talk_text="Pelo menos um marcou talvez, e ninguém recusou.",
            hidden="{n} itens ficaram de fora porque pelo menos um dos dois marcou que não é para si.",
            none_go="Nenhum quero viver coincidiu ainda. Olhem os itens para conversar.",
            tag3="{n} já viveu", share_btn="Baixar imagem", share_solo="Antes de partir: o amor que eu quero viver", share_pair="{x} e {y}: a lista do casal", line_solo="Já vivi {d} de {a}. Quero viver {q}.",
        ),
    ),
    # ------------------------------------------------------------------ Antes de Partir: Sexo
    sexlist=dict(
        v=4, adult=True, bar="done", pick=False,
        kicker="Antes de Partir: Sexo", title="O que eu já vivi e o que eu quero viver",
        lead=("A lista do que viver no sexo antes de partir: {n} itens entre práticas, posições, ritmos, papéis, ocasiões e lugares. Marque o que já viveu, o que quer viver e o que não é para você. "
              "Serve para se conhecer, para ter assunto e, a dois, para descobrir o que os dois querem sem ninguém precisar propor primeiro. "
              "Tudo aqui pressupõe adultos e o consentimento de todos os envolvidos."),
        options=_OPT_BUCKET,
        how=[("Você marca item por item", "Não é para mim, talvez, quero viver, ou já vivi. Não é competição: a lista serve para se conhecer, não para pontuar."),
             ("Fica só no seu aparelho", "As respostas ficam guardadas no seu navegador, sem conta e sem servidor. Volte para atualizar quando quiser."),
             ("A dois, sem constrangimento", "Mande o link para o par. O cruzamento mostra só o que os dois querem; o que um recusou não aparece para ninguém.")],
        notes=["Tudo aqui vale entre adultos e com o consentimento de todos os envolvidos, dado antes e que pode ser retirado a qualquer momento.",
               "Quantidade não mede nada. Uma lista curta não é atraso, e não é para mim é uma resposta completa.",
               "Sexo em lugar público pode ser crime e expõe quem não escolheu ver; se uma criança presenciar, é violência contra ela. Os lugares públicos ficam num grupo à parte, com esse aviso: marcar ali registra uma vontade ou uma história, não é recomendação. A alternativa está no grupo Adrenalina, sem plateia.",
               "Foto e vídeo íntimos só existem com o consentimento de quem aparece, e divulgar sem consentimento é crime."],
        sections=[
            dict(id="praticas", title="Práticas", lead="O que se faz: do beijo ao que envolve mais gente.", adult=True, default=True, groups=[
                dict(id="comecos", title="Começos e encontros", items=[
                    "Dar um beijo de língua.", "Ter um sonho erótico.", "Mandar nudes para quem quer receber.", "Receber nudes de quem quis mandar.", "Sexo por mensagem, telefone ou vídeo.", "Um amasso longo, sem ir além.",
                    "Transar com alguém que eu amo.", "Transar no primeiro encontro.", "Sexo casual, sem compromisso.", "Sexo com um amigo ou uma amiga.", "Sexo de reconciliação.",
                    "Transar com alguém de outro país."]),
                dict(id="dar", title="Dar e receber", items=[
                    "Fazer sexo oral.", "Receber sexo oral.", "Sexo vaginal.", "Sexo anal, penetrando.", "Sexo anal, sendo penetrado.", "Masturbar alguém.", "Ser masturbado por alguém.",
                    "Masturbação mútua.", "Espanhola.", "Beijo grego, fazendo.", "Beijo grego, recebendo.", "Sentar no rosto, ou ter alguém sentado no meu (facesitting).",
                    "Inversão de papéis na penetração (pegging).", "Dupla penetração, com brinquedo ou com mais gente.", "Fazer ou receber uma massagem erótica."]),
                dict(id="posicoes", title="Posições", items=[
                    "Papai e mamãe.", "De ladinho.", "De quatro.", "Meia nove.", "Por cima (cowgirl).", "Por cima, de costas (cowgirl invertido).", "Sentados na cadeira.", "Tesoura.",
                    "Em pé.", "No colo, contra a parede.", "Posição em T.", "Flor de lótus: sentados de frente, abraçados.", "Pernas nos ombros.", "Na beira da cama ou da mesa."]),
                dict(id="ritmo", title="Ritmo e orgasmo", items=[
                    "Transar bem devagar.", "Transar bem rápido.", "Fazer sexo por mais de uma hora.", "Transar várias vezes na mesma noite.", "Gozar sendo masturbado.",
                    "Gozar com sexo oral.", "Gozar com penetração.", "Gozar ao mesmo tempo.", "Ter orgasmos múltiplos.", "Fazer alguém gozar com as mãos.", "Fazer alguém gozar com sexo oral.",
                    "Fazer alguém gozar com penetração.", "Fazer alguém ter orgasmos múltiplos.", "Gozar na boca, combinado antes.", "Gozar no rosto ou no corpo, combinado antes.",
                    "Squirt: ter ou provocar.", "Segurar o orgasmo várias vezes antes de gozar (edging).", "Sexo tântrico."]),
                dict(id="sentidos", title="Sentidos e brinquedos", note="Vendar e prender pedem combinado antes e uma palavra de segurança.", items=[
                    "Usar um vibrador em alguém.", "Deixar usarem um vibrador em mim.", "Lubrificante de temperatura.", "Vendar alguém.", "Ser vendado.", "Prender ou algemar alguém.",
                    "Ser preso ou algemado.", "Gelo ou vela de massagem.", "Comida na brincadeira.", "Sexo em frente ao espelho.", "Lingerie ou fantasia.", "Plug, anel ou outro brinquedo.",
                    "Brinquedo com controle remoto."]),
                dict(id="papeis", title="Papéis e poder", note="Sempre combinado antes, com palavra de segurança, e parando na hora em que alguém pedir. Acordar com carícias só vale quando a pessoa disse antes, acordada, que quer isso: são carícias que acordam, não sexo com quem dorme. Quem está dormindo não consente, e a pessoa, depois de acordar, decide se quer continuar.", items=[
                    "Dar tapas combinados.", "Levar tapas combinados.", "Dominar.", "Ser dominado.", "Encenar personagens.", "Fazer um striptease.", "Receber um striptease.",
                    "Fazer um lap dance.", "Receber um lap dance.", "Puxão de cabelo e pegada forte.", "Falar sacanagem.", "Realizar uma fantasia contada pelo par.",
                    "Ter uma fantasia minha realizada pelo par.", "Acordar o par com carícias, porque ele pediu isso antes.", "Ser acordado com carícias, tendo pedido isso antes."]),
                dict(id="ver", title="Ver e ser visto", items=[
                    "Assistir a alguém transando, com consentimento (voyeurismo).", "Deixar alguém me assistir transando, com o acordo de todos.", "Ver pornô acompanhado.", "Tirar fotos durante o sexo, com o sim de quem aparece.",
                    "Gravar um vídeo só para nós.", "Publicar conteúdo adulto numa plataforma para maiores, sem identificação e com o consentimento de todos que aparecem.", "Ir a uma casa de striptease.",
                    "Ir a uma casa de swing.", "Ir a uma praia de nudismo.", "Ir a uma festa liberal ou fetichista."]),
                dict(id="gente", title="Com mais gente", note="Sempre com o consentimento de todos os envolvidos, proteção e exames em dia.", items=[
                    "Ménage com duas mulheres.", "Ménage com dois homens.", "Ménage com uma mulher e um homem.", "Troca de casais.", "Sexo em duplas, no mesmo ambiente que outro casal.",
                    "Sexo em grupo.", "Ficar com alguém de um gênero com que nunca fiquei."]),
                dict(id="ocasioes", title="Ocasiões", items=[
                    "Passar a virada do ano transando.", "Sexo no meu aniversário.", "Sexo na lua de mel.", "Sexo de manhã, ao acordar.", "Depois de uns drinques, os dois ainda lúcidos.",
                    "Um fim de semana inteiro quase sem sair da cama.", "Sexo em viagem.", "Em silêncio, com gente em casa."]),
            ]),
            dict(id="lugares", title="Lugares", lead="Onde: da própria cama aos lugares que dão frio na barriga.", adult=True, default=True, groups=[
                dict(id="casa", title="Em casa", items=[
                    "Na minha cama.", "Na cama do par.", "Na cozinha.", "Na sala, no sofá.", "No banheiro.", "No chuveiro.", "Na banheira.", "Na sacada ou na varanda, sem ninguém vendo.",
                    "Na escada.", "No chão.", "Em cima da mesa.", "No quintal ou no jardim, sem vizinhos à vista."]),
                dict(id="fora", title="Fora de casa", items=[
                    "No motel.", "Num hotel.", "Numa casa alugada para as férias.", "Na casa de um amigo, no quarto de hóspedes.", "Na casa dos pais de alguém.",
                    "Na casa de alguém que acabei de conhecer.", "Numa barraca de acampar.", "Em outro país."]),
                dict(id="transporte", title="Carro e viagem", items=[
                    "Dentro do carro, sem ninguém por perto.", "No capô do carro, num lugar isolado.", "Num barco.", "Na cabine de um trem ou de um navio.", "Numa van ou num motorhome de viagem."]),
                dict(id="arlivre", title="Ao ar livre", note="Só onde ninguém que não consentiu possa ver ou ouvir.", items=[
                    "Numa praia deserta.", "Numa piscina só nossa.", "No mar, longe de todo mundo.", "Na chuva.", "Na floresta ou numa trilha.", "Numa cachoeira.", "Sob as estrelas."]),
                dict(id="semplateia", title="Adrenalina, sem plateia", note="A mesma adrenalina, sem expor ninguém: só onde quem não consentiu não possa ver nem ouvir.", items=[
                    "Numa cabine reservada de uma casa noturna para adultos.", "Num camarote ou numa sala privada, só nossa.",
                    "Num hotel, de frente para a janela, com a luz apagada.", "Num lugar onde dá para ouvir gente por perto, sem que ninguém veja nem ouça."]),
                dict(id="publico", title="Lugares públicos", note="Sexo em lugar público pode ser crime: no Brasil é o ato obsceno, o popular atentado ao pudor, e quase todo país tem lei parecida. E há um risco que não depende de você: alguém pode aparecer. Se for uma criança, o que era aventura vira violência contra ela, e a lei pune com muito mais rigor. Marcar um item aqui registra uma vontade ou uma história; não é recomendação. A versão sem plateia está no grupo anterior.", items=[
                    "No provador de uma loja.", "Na escada de um prédio.", "No corredor de emergência de um shopping.", "No estacionamento.", "No elevador.", "No banheiro de um bar.",
                    "No cinema.", "No teatro.", "Na balada.", "Numa festa de aniversário.", "Na roda-gigante.", "Numa biblioteca.", "Na faculdade.", "No trabalho.", "Na rua.",
                    "No avião.", "No ônibus de viagem."]),
            ]),
        ],
        t=dict(
            see="Ver a minha lista", solo_title="A sua lista do sexo", bar_title="Quanto você já viveu, por grupo",
            want_title="O que você quer viver", maybe_title="Os seus talvez", done_title="O que você já viveu",
            want_empty="Você não marcou nenhum quero viver. Tudo bem: a lista serve para se conhecer, não para se cobrar.",
            link_title="Compare com o par", link_text="Mande este link. Quem abrir responde sem ver as suas respostas, e o cruzamento mostra só o que os dois querem.",
            pair_title="O que os dois querem viver", pair_sum="{go} coisas que os dois querem viver, {keep} que os dois já viveram e {talk} para conversar.",
            go_title="Os dois querem viver", go_text="Ninguém precisou propor primeiro. Quando um já viveu, pode conduzir.",
            keep_title="Os dois já viveram", keep_text="O que já está na história dos dois, juntos ou não.",
            talk_title="Para conversar", talk_text="Pelo menos um marcou talvez, e ninguém recusou. Talvez não é sim: conversem sem pressão.",
            hidden="{n} itens ficaram de fora porque pelo menos um dos dois marcou que não é para si. Eles não aparecem, e ninguém precisa se explicar.",
            none_go="Nenhum quero viver coincidiu ainda. Olhem os itens para conversar.",
            tag3="{n} já viveu", share_btn="Baixar imagem", share_solo="Antes de partir: o sexo que eu quero viver", share_pair="{x} e {y}: o que os dois querem viver", line_solo="Já vivi {d} de {a}. Quero viver {q}.",
        ),
    ),
)
for _L in LISTS.values():
    _L["n"] = sum(len(g["items"]) for s in _L["sections"] for g in s["groups"])
    _L["lead"] = _L["lead"].replace("{n}", str(_L["n"]))

UI.update(
    bl_who="Quem responde?", bl_partner="Nome do par (opcional, para o cruzamento)", bl_parts="Quais partes você quer abrir?",
    bl_adult_check="Tenho 18 anos ou mais e quero ver conteúdo sexual adulto.", bl_adult_tag="18+", bl_legend="As respostas valem para todos os itens. Pode pular o que quiser.",
    bl_group_of="Grupo {i} de {n}", bl_saved="Você tem respostas guardadas neste aparelho, de {date}.", bl_view="Ver a minha lista", bl_update="Atualizar as respostas",
    bl_answered="{n} de {N} itens respondidos.", bl_p2_title="{me} já respondeu. Agora é a sua vez.", bl_p2_text="Você responde sem ver as respostas de {me}. O cruzamento aparece no fim, e só mostra o que coincide.",
    bl_p2_parts="Você responde as mesmas partes que {me} abriu.", bl_kicker_pair="{k} · {x} e {y}", bl_empty_group="Nada aqui.", bl_copy="Copiar link", bl_redo="Apagar e recomeçar",
    bl_warn="Quem tem o link tem as suas respostas: elas vão codificadas, mas sem senha. Mande só para o par.", bl_done_p2="Pronto. Mande este link de volta para o resultado aparecer do outro lado também.",
    bl_none="Nada respondido ainda.", bl_count="{n} itens", bl_again="Sortear outra", bl_yes_pct="{p}%",
)

# Régua de educação sexual (2026-11-27): quanto a pessoa sabe sobre corpo, prazer, consentimento e prevenção
SLIDERS.append(
    dict(key="educacao-sexual", slug="educacao-sexual", group="sexualidade", more=True, name="Educação sexual", poles=("aprendi por conta", "bem informado"),
         pos=["quase nenhuma", "com lacunas", "o básico", "boa", "ampla"], presumed=2,
         measures="Quanto você sabe, de fonte confiável, sobre o corpo, o prazer, o consentimento, a contracepção e as infecções sexualmente transmissíveis, e o quanto consegue conversar sobre isso.",
         pos_text=["Quase tudo o que sei veio de pornô, de amigos ou do improviso.", "Sei algumas coisas, mas tenho lacunas e vergonha de perguntar.", "Sei o básico de prevenção e de consentimento; sobre prazer, aprendi na prática.",
                   "Sei bem como o meu corpo e o do outro funcionam, e falo disso sem travar.", "Estudo o assunto, faço exames em dia e converso sobre sexo com naturalidade."],
         why0="Presume-se que todo adulto sabe o básico, mas poucos tiveram educação sexual de verdade: a maioria aprendeu sozinha, e o pornô ensinou um roteiro que não é o do prazer real.",
         not_="Não mede experiência nem quantidade de parceiros: dá para ter vivido muito e saber pouco, e saber muito tendo vivido pouco. Também não mede desejo.",
         links="Com Abertura de diálogo, com os Limites e com o Manter a Chama: quem sabe nomear o que quer e o que não quer combina melhor. Distâncias grandes entre o par nesta régua pedem paciência de quem sabe mais, não pressa."))
assert len(SLIDERS) == 36

GLOSSARY += [
    ("sexualidade", "Educação sexual", "O que se sabe, de fonte confiável, sobre corpo, prazer, consentimento, contracepção e infecções sexualmente transmissíveis. Régua extra da Autodescoberta: não mede experiência.", "selfdiscover"),
    ("sexualidade", "Consentimento", "O sim livre, informado e específico, dado antes e que pode ser retirado a qualquer momento. Um sim para agradar ou por insistência não é consentimento.", "sexlist"),
    ("sexualidade", "Palavra de segurança", "A palavra combinada antes que interrompe na hora qualquer prática, sem discussão. Indispensável em jogos de poder.", "spark"),
    ("sexualidade", "Lista de sim, não e talvez", "Cada um marca sozinho o que quer, o que não quer e o que talvez queira; o cruzamento mostra só as coincidências. É o formato do Manter a Chama e do Antes de Partir: Sexo.", "spark"),
    ("sexualidade", "Antes de partir (bucket list)", "A lista do que se quer viver antes que a vida passe; em inglês, bucket list. No site há duas: Antes de Partir: Amor e Antes de Partir: Sexo.", "lovelist"),
    ("sexualidade", "Swing", "Troca de casais. No soft swing a troca fica em beijos e toques; na troca completa inclui sexo. Sempre com o acordo dos quatro.", "spark"),
    ("sexualidade", "Ménage", "Sexo a três. Só funciona quando os três querem e o casal combinou antes o que pode e o que não pode.", "spark"),
    ("sexualidade", "Passe livre", "A permissão combinada para ficar com outra pessoa numa ocasião definida, sem que a relação deixe de ser exclusiva no resto do tempo.", "spark"),
    ("sexualidade", "Voyeurismo e exibicionismo", "O prazer de assistir e o prazer de ser assistido. Entre adultos que consentem é uma preferência; com quem não consentiu é violação.", "sexlist"),
    ("sexualidade", "Pegging", "Inversão de papéis na penetração: quem costuma ser penetrado penetra o par, com cinta ou brinquedo.", "sexlist"),
    ("sexualidade", "Edging", "Chegar perto do orgasmo e recuar, várias vezes, para prolongar e intensificar.", "sexlist"),
    ("mecanismos", "Novidade compartilhada", "O que a rotina gasta e a Paixão pede. Nos experimentos de Aron (2000), casais que fizeram juntos atividades novas e empolgantes relataram melhora na qualidade da relação; o modelo de autoexpansão propõe que isso combate o tédio.", "spark"),
]

# ---------------------------------------------------------------------------
# Mitologia Sexual (2026-11-27): teste de educação sexual, mito ou verdade, com explicação em cada item.
# Item = (afirmação, 1 se é verdade / 0 se é mito, explicação). Motor: app.js, myths. Ao mexer nos itens, subir "v".
# Viés declarado: liberdade sexual com responsabilidade (consentimento, comunicação, inteligência emocional).
# ---------------------------------------------------------------------------
PATHS["myths"] = "mitologia-sexual.html"
NAV.insert(8, ("myths", "Mitos"))
TOOLS.insert(7, dict(key="myths", name="Mitologia Sexual", kicker="Mito ou verdade",
                     text="O quanto você sabe sobre sexo: consentimento, assédio, pressão, prazer, corpo, prevenção, julgamento e acordos. Cada resposta vem com a explicação. Tem versão curta e versão completa."))
# Menu em três grupos (2026-11-27): Início e Teoria ficam soltos; o resto abre por categoria, com o nome completo de cada ferramenta
NAV_GROUPS = [("Para mim", ["selflove", "selfdiscover", "myths", "lovelist", "sexlist"]), ("Sobre alguém", ["scale", "stay", "portraits"]), ("A dois", ["couple", "limits", "spark"])]
PAGES["theory_group"] = "A teoria"
PAGES["tools_menu"] = "Ferramentas"
PAGES["tools_title"] = "Onze ferramentas"
PAGES["tools"]["myths"] = ("Mitologia Sexual", "Teste de educação sexual: mito ou verdade sobre consentimento, assédio, pressão, prazer, corpo, prevenção e traição. Cada resposta vem com a explicação.", "Mitologia Sexual: teste de educação sexual", None)

MYTHS = dict(
    v=7, kicker="Mitologia Sexual", title="O que você sabe mesmo sobre sexo?",
    lead=("Quase ninguém teve educação sexual de verdade. Aprendemos com amigos, com o pornô e com o improviso, e o que sobra é uma mitologia: ideias que todo mundo repete e que estão erradas. "
          "Aqui estão {n} afirmações em doze temas. Para cada uma, você diz se é mito ou verdade, e a explicação aparece na hora. "
          "O ponto de vista é declarado: liberdade sexual, sim, e com responsabilidade. Sem consentimento, sem conversa e sem cuidar de quem está com você, não é liberdade."),
    options=["Mito", "Verdade", "Não sei"],
    how=[("Mito ou verdade", "Você lê a afirmação e responde: verdade, mito ou não sei. Não sei é uma resposta honesta, e vale mais do que chutar."),
         ("A explicação vem na hora", "Assim que você confirma a resposta, aparece se acertou e por quê. Onde há pesquisa ou lei por trás, o texto diz qual."),
         ("O resultado é um mapa", "No fim, os acertos por tema e a lista dos mitos em que você acreditava. Fica só no seu aparelho.")],
    notes=["Errar aqui não é vergonha: é o resultado esperado de quem nunca foi ensinado. O teste serve para aprender, não para dar nota à pessoa.",
           "As pessoas são diferentes: umas mais recatadas, outras mais abertas, e os dois jeitos são legítimos. Ninguém precisa ser pressionado a nada, e ninguém precisa controlar o que os outros fazem com o próprio corpo, desde que não prejudiquem ninguém.",
           "Há gradação entre o que é errado. Sexo sem consentimento é violência; tocar em quem não quer é importunação; insistir, pressionar e ignorar o prazer do outro é desrespeito. Nada disso é a mesma coisa, e tudo isso importa.",
           "As leis citadas mudam de país para país. Onde o texto fala do Brasil, é a lei brasileira; nos outros casos, vale conferir a do lugar onde você vive.",
           "Se alguma afirmação tocar numa experiência difícil, pare quando quiser. Procurar ajuda é força: os canais estão no aviso completo, na página Sobre."],
    themes=[
        dict(id="consentimento", title="Consentimento", lead="O que é um sim, e tudo o que não é.", items=[
            ("Se a pessoa não disse não, é porque consentiu.", 0, "Silêncio não é sim. Congelar e ficar imóvel são reações comuns ao medo. Consentimento é um sim claro, dado livremente."),
            ("Quem consentiu no começo pode desistir no meio, e a outra pessoa tem de parar.", 1, "O consentimento pode ser retirado a qualquer momento, e continuar depois disso é violência."),
            ("Quem seduziu, flertou a noite toda ou chamou para casa e depois desistiu fica devendo alguma coisa à outra pessoa.", 0, "Mudar de ideia é um direito em qualquer etapa, e não cria dívida. A frustração de quem ouviu o não é compreensível; cobrar, insistir ou punir não é."),
            ("Começar as preliminares e não querer ir até o sexo é um direito.", 1, "Cada etapa pede o seu próprio sim. Beijo, carícia e tirar a roupa não são promessa do que vem depois."),
            ("Quando alguém pede para parar no meio do sexo, é porque o sexo deu errado.", 0, "É o consentimento funcionando. Parar na hora, sem drama e sem cobrança, é o que deixa a pessoa segura para dizer sim de novo outro dia."),
            ("Quem está dormindo, desacordado ou bêbado demais para entender o que acontece não pode consentir.", 1, "Sem condições de entender e de decidir, não existe consentimento, mesmo que a pessoa não resista."),
            ("Num namoro ou num casamento, sexo é obrigação: não existe estupro entre casal.", 0, "Relacionamento não é consentimento permanente. Sexo forçado pelo parceiro é violência sexual, e a lei de muitos países, entre eles o Brasil, reconhece isso."),
            ("Aceitar uma coisa (um beijo, ir para a casa de alguém, tirar a roupa) é aceitar tudo o que vem depois.", 0, "O consentimento é específico: vale para aquilo que foi aceito, e cada passo novo pede um novo sim."),
            ("Tirar a camisinha escondido durante o sexo é só uma travessura.", 0, "A pessoa consentiu com sexo protegido. Tirar escondido (stealthing) viola esse consentimento e já é tratado como crime em vários países."),
            ("Roupa curta, flerte ou fama de fácil funcionam como um convite.", 0, "Nada disso é consentimento. O único convite é o que a pessoa faz, com palavras ou gestos claros, para aquilo e naquele momento."),
            ("Quem consentiu ontem consentiu hoje.", 0, "Consentimento não acumula. Cada vez é uma vez, inclusive em relações longas."),
            ("Perguntar posso ou você quer estraga o clima.", 0, "Perguntar faz parte do jogo e pode ser dito de mil jeitos. O que estraga o clima é seguir em frente com alguém que não queria."),
            ("Um sim dado por medo, por insistência ou só para a pessoa parar de pedir não é consentimento.", 1, "Consentimento precisa ser livre. Um sim arrancado é obediência, não vontade."),
            ("Só existe violência sexual quando há força física.", 0, "Ameaça, chantagem, abuso de autoridade e aproveitar-se de quem não tem condições de decidir também são violência sexual, mesmo sem um empurrão."),
            ("Homens também podem ser vítimas de violência sexual.", 1, "Podem, de qualquer agressor, e costumam denunciar menos por vergonha e por medo de não serem levados a sério."),
            ("Ereção ou lubrificação provam que a pessoa quis.", 0, "São respostas automáticas do corpo, que podem acontecer sem desejo e até durante uma violência. Os pesquisadores chamam isso de não concordância da excitação. Corpo não consente; pessoa consente."),
        ]),
        dict(id="importunacao", title="Importunação e assédio", lead="O que se faz com o corpo e o espaço de quem não pediu.", items=[
            ("Passar a mão em alguém numa festa, sem a pessoa querer, é brincadeira.", 0, "É tocar sem consentimento. No Brasil é crime de importunação sexual desde 2018, e é crime em muitos outros países."),
            ("Encoxar alguém no ônibus ou no metrô lotado é crime em muitos países.", 1, "É ato libidinoso sem consentimento. No Brasil, é importunação sexual, com pena de prisão."),
            ("Roubar um beijo é romântico.", 0, "Beijo sem consentimento é um ato sexual imposto. Romântico é o beijo que os dois queriam."),
            ("Segurar alguém pelo braço para a pessoa não ir embora da conversa é só insistência de quem está interessado.", 0, "Segurar à força é intimidação. Quem quer ir embora tem de poder ir, sem precisar se soltar de ninguém."),
            ("Cantada de desconhecido na rua é elogio, e quem recebe deveria agradecer.", 0, "Para quem recebe, costuma ser constrangimento ou medo, não elogio. Ninguém pediu a opinião de um estranho sobre o próprio corpo."),
            ("Mandar foto íntima para quem não pediu é uma forma de assédio.", 1, "É impor conteúdo sexual a quem não consentiu em ver. Alguns países já tratam isso como crime."),
            ("Chefe ou professor que condiciona emprego, nota ou promoção a favores sexuais comete assédio sexual.", 1, "É o uso do poder para obter sexo. No Brasil, é o crime de assédio sexual, que os tribunais já aplicaram também a professor e aluno."),
            ("Continuar procurando a pessoa depois de ela dizer que não tem interesse é persistência, e persistência conquista.", 0, "Depois do não, insistir é desrespeito. Repetido, pode virar perseguição, que é crime no Brasil desde 2021."),
            ("Comentários sobre o corpo de colegas de trabalho, mesmo em tom de elogio, podem ser assédio.", 1, "No trabalho ninguém escolheu ser avaliado pelo corpo. O que conta é o efeito sobre quem ouve, não a intenção de quem fala."),
            ("Demonstrar interesse com respeito, uma vez, e aceitar a resposta não é assédio.", 1, "Flertar é legítimo. A diferença está em perguntar em vez de impor, e em aceitar o não na primeira vez. Onde há hierarquia, como entre chefe e subordinado, o cuidado precisa ser maior."),
            ("Se a pessoa riu ou ficou sem graça, é porque gostou.", 0, "Rir e ficar sem graça são formas comuns de se proteger numa situação desconfortável. Não são um sim."),
            ("Mostrar os genitais ou se masturbar na frente de quem não consentiu é violência, mesmo sem encostar.", 1, "Violência sexual não exige toque. Impor um ato sexual à vista de alguém é crime em muitos países."),
        ]),
        dict(id="pressao", title="Pressão, insistência e dúvida", lead="A zona em que não houve força, e mesmo assim não foi livre.", items=[
            ("Se a pessoa hesita na hora de subir para o seu apartamento, o certo é insistir até ela se decidir.", 0, "Dúvida não é sim. O certo é não insistir e deixar a porta aberta: quem quiser, volta."),
            ("Insistir até a pessoa ceder é uma forma de coerção, mesmo sem ameaça.", 1, "Vencer alguém pelo cansaço produz um sim que não é livre. A pesquisa chama isso de coerção sexual verbal."),
            ("Se você me amasse, faria é um argumento justo.", 0, "É chantagem emocional: usa o amor como moeda. Amar não obriga ninguém a nenhuma prática."),
            ("Emburrar, dar gelo ou fazer a pessoa se sentir culpada depois de um não é uma forma de pressão.", 1, "É punir o não. Quem aprende que recusar custa caro passa a dizer sim por medo."),
            ("Dar bebida para a pessoa ficar mais fácil é sedução.", 0, "É tirar de propósito a capacidade de decidir. Sexo com quem não tem condições de consentir é violência."),
            ("Quem pagou o jantar tem direito a esperar algo em troca.", 0, "Gentileza não é adiantamento. Ninguém deve sexo por jantar, presente, carona ou hospedagem."),
            ("Depois de começar, o homem não consegue mais parar.", 0, "Consegue. Parar pode ser frustrante, mas é sempre possível, e é obrigação quando o outro pede."),
            ("Um talvez ou um agora não deve ser tratado como não, por enquanto.", 1, "Só o sim claro autoriza. Talvez quer dizer conversa ou espera, nunca siga em frente."),
            ("Ameaçar terminar se a pessoa não aceitar uma prática é negociar.", 0, "Dizer que uma diferença é importante para você é honesto. Usar a ameaça para arrancar um sim é coerção."),
            ("Ficar muito excitado sem chegar ao orgasmo faz mal à saúde.", 0, "Pode dar um desconforto passageiro, que é inofensivo e passa sozinho. Não é doença e não cria dívida para ninguém."),
            ("Dizer não a quem você ama, sem dar explicação, é um direito.", 1, "Ninguém precisa justificar um não. Explicar pode ajudar a relação, mas não é condição para o não valer."),
            ("Combinar uma coisa e fazer outra no meio do sexo, sem perguntar, quebra o consentimento.", 1, "O sim valia para o que foi combinado. Mudar de prática sem perguntar é decidir sozinho pelo corpo do outro."),
        ]),
        dict(id="prazer", title="Prazer e o roteiro do pornô", lead="O que a tela ensinou e o que o corpo de verdade pede.", items=[
            ("O sexo do pornô mostra como o sexo costuma ser.", 0, "Pornô é encenação: atores, cortes, ângulos e roteiro. Não mostra a conversa, o lubrificante, a camisinha, a pausa nem o que deu errado."),
            ("Assistir pornô de forma compulsiva, sem conseguir parar mesmo quando atrapalha a vida, é um problema de saúde que merece ajuda.", 1, "A Organização Mundial da Saúde reconhece o transtorno do comportamento sexual compulsivo, diagnóstico usado também para o uso descontrolado de pornografia: meses de perda de controle, com sofrimento ou prejuízo na vida. Os especialistas ainda discutem se vício é a palavra certa, e a OMS não o classificou assim; que faz mal e tem tratamento, ninguém discute."),
            ("Quem assiste pornô de vez em quando já está viciado.", 0, "O que define o problema é a perda de controle e o prejuízo na vida, não a frequência. Sentir culpa por desaprovar o pornô não é, sozinho, sinal de transtorno."),
            ("A maioria das mulheres chega ao orgasmo só com a penetração.", 0, "Numa pesquisa americana com mais de mil mulheres, publicada em 2018, cerca de uma em cada cinco disse que só a penetração bastava. Para quase três em cada quatro, o estímulo no clitóris é necessário ou torna o orgasmo melhor."),
            ("O clitóris é muito maior do que a parte que se vê.", 1, "A parte visível é só a ponta. O órgão continua por dentro, com vários centímetros, ao redor da entrada da vagina."),
            ("O sexo termina quando o homem goza.", 0, "Isso é o roteiro do pornô, não uma regra. O sexo termina quando os dois quiserem, e o prazer de um não encerra o do outro."),
            ("Em relações entre homem e mulher, elas têm orgasmo com menos frequência do que eles.", 1, "É a chamada disparidade do orgasmo, medida em grandes pesquisas. Ela é bem menor quando há sexo oral, estímulo do clitóris e conversa, o que aponta para o roteiro, não para o corpo."),
            ("Fingir orgasmo ajuda a relação.", 0, "Fingir ensina o parceiro a repetir exatamente o que não funciona. Dizer o que funciona é mais difícil e resolve."),
            ("Usar lubrificante é sinal de que há algo errado.", 0, "A lubrificação varia com o ciclo, a idade, os remédios e o cansaço. Lubrificante dá conforto e prazer, e protege a camisinha de rasgar."),
            ("Sexo bom é sexo que dura muito.", 0, "Numa pesquisa pequena com terapeutas sexuais dos Estados Unidos e do Canadá, de 3 a 13 minutos de penetração foram considerados adequados ou desejáveis. Duração não mede prazer."),
            ("O tamanho do pênis é o que mais conta para o prazer da outra pessoa.", 0, "Atenção, ritmo, estímulo no lugar certo e conversa contam muito mais. A preocupação com tamanho é mais um efeito do pornô."),
            ("Cuidar só do próprio prazer e ignorar o do outro é um jeito egoísta de fazer sexo, mesmo com consentimento.", 1, "Consentimento é o mínimo, não a meta. Sexo a dois em que só um importa trata o outro como instrumento."),
            ("Práticas comuns no pornô, como apertar o pescoço, dar tapa ou gozar no rosto, podem ser feitas sem perguntar, porque todo mundo espera.", 0, "Nenhuma prática dispensa acordo. E apertar o pescoço tem risco sério mesmo sem deixar marca: não existe forma garantidamente segura de fazer."),
            ("Dá para ter sexo ótimo sem penetração.", 1, "Sexo é muito mais do que penetração. Para muita gente, e em muitos corpos, o melhor está no resto."),
            ("Masturbação faz mal à saúde.", 0, "Não faz. É uma forma segura de conhecer o próprio corpo, em qualquer idade adulta e com ou sem parceiro."),
            ("Perder a ereção ou não ter orgasmo de vez em quando é comum e não quer dizer falta de desejo.", 1, "Cansaço, ansiedade, bebida e distração bastam para isso. Vira questão médica só quando é frequente e incomoda."),
            ("Sentir dor no sexo é normal, especialmente para a mulher.", 0, "Dor é sinal para parar. Costuma faltar excitação, tempo ou lubrificante; se persistir, é caso de consulta, não de aguentar."),
            ("A primeira vez sempre dói e sempre sangra.", 0, "Muita gente não sente dor nem sangra. Calma, excitação e lubrificação fazem mais diferença do que qualquer mito sobre o hímen."),
        ]),
        dict(id="corpo", title="Corpo, desejo e autodescoberta", lead="Como o corpo funciona, sem as lendas, e por que vale conhecer o seu.", items=[
            ("Explorar o próprio corpo é coisa de quem não tem parceiro.", 0, "Conhecer o próprio corpo é para todo mundo, com ou sem par. Quem sabe do que gosta consegue mostrar ao outro."),
            ("Conhecer o próprio corpo sozinho ajuda a ter prazer a dois.", 1, "Onde, como e em que ritmo o seu corpo responde é uma informação que nenhum parceiro tem como adivinhar."),
            ("Olhar os próprios genitais com atenção, com um espelho se for preciso, é uma forma saudável de se conhecer.", 1, "Muita gente nunca olhou. Conhecer a própria anatomia ajuda no prazer e a notar cedo quando algo muda."),
            ("Dá para saber se uma mulher é virgem examinando o hímen.", 0, "Não dá. A Organização Mundial da Saúde afirma que o chamado teste de virgindade não tem base científica e viola direitos humanos."),
            ("A vagina alarga de forma permanente em quem teve muitos parceiros.", 0, "A vagina é um canal muscular elástico, que volta ao estado de repouso. O número de parceiros não muda a anatomia de ninguém."),
            ("Homens têm sempre mais desejo do que mulheres.", 0, "Na média, os estudos encontram mais desejo relatado por homens, mas a variação entre pessoas é enorme. Em muitos casais é a mulher quem deseja mais."),
            ("O desejo pode aparecer do nada ou só depois do estímulo, e os dois jeitos são normais.", 1, "São o desejo espontâneo e o desejo responsivo. Quem só sente vontade depois que o carinho começa não tem defeito nenhum."),
            ("Cheiro próprio, corrimento e pelos na vulva são sinais de falta de higiene.", 0, "São características de um corpo saudável. A vagina se limpa sozinha, e as duchas internas estão associadas a mais infecções."),
            ("Pessoas com deficiência não têm vida sexual.", 0, "Têm desejo, vida sexual e direito à educação sexual como qualquer pessoa, e a deficiência, por si, não tira a capacidade de consentir. Vale a regra de todo mundo: quem não tem condições de entender e de decidir sobre o ato não pode consentir, e sexo com essa pessoa é violência. Isso se avalia caso a caso, não pelo diagnóstico."),
            ("Depois de certa idade, o sexo acaba.", 0, "Muda, mas não acaba. Muita gente segue com vida sexual ativa depois dos 60 e dos 70."),
            ("Dificuldade de ereção e ejaculação precoce são comuns e têm tratamento.", 1, "São das queixas sexuais mais frequentes entre homens. Têm tratamento, e a vergonha de falar é o maior obstáculo."),
            ("A orientação sexual pode ser mudada com terapia.", 0, "As chamadas terapias de conversão não funcionam e fazem mal. São condenadas pelas principais entidades de saúde, e desde 1999 os psicólogos brasileiros são proibidos de oferecer tratamentos de cura da homossexualidade."),
        ]),
        dict(id="corpos", title="Corpos diferentes, corpo perfeito", lead="Tamanhos, cores, formas, pelos e a pressão para consertar o que não está quebrado.", items=[
            ("Existe um formato normal para os genitais, e quem foge dele tem um problema.", 0, "Vulvas, clitóris, pênis, seios, mamilos e ânus variam muito em tamanho, cor e formato. O que aparece no pornô é uma amostra escolhida, e muitas vezes operada, não o padrão. A Labia Library, de uma organização australiana de saúde da mulher, mostra essa variedade em fotos reais e sem retoque.", [("Labia Library", "https://www.labialibrary.org.au/")]),
            ("Um seio maior que o outro, pequenos lábios que aparecem para fora e um pênis levemente curvo são variações comuns.", 1, "Assimetria é a regra, não a exceção. Vale uma consulta quando há dor, mudança repentina ou uma curvatura que atrapalha."),
            ("A pele dos genitais e do ânus costuma ser mais escura do que a do resto do corpo, e isso é normal.", 1, "Acontece em qualquer tom de pele, por efeito dos hormônios. Clareamento íntimo é procedimento estético, não necessidade de saúde."),
            ("Pênis e vulvas são partes do corpo como as outras: não pedem culto nem vergonha.", 1, "Tratar os genitais como troféu ou como tabu dá a eles um peso que atrapalha: vira ansiedade de desempenho de um lado e vergonha do outro. São partes comuns do corpo, e todo mundo tem as suas."),
            ("Depilar os pelos pubianos é mais higiênico.", 0, "Não há motivo médico nem de higiene para tirar os pelos, e a depilação pode irritar, encravar e ferir a pele. Ter, aparar ou tirar é gosto de quem é dono do corpo."),
            ("Quem tem uma preferência pode exigir que o par se depile, ou que deixe de se depilar.", 0, "Pedir não tem problema: preferência se diz. O que passa do limite é exigir, e quem ouve o pedido não é obrigado a aceitar. A decisão é de quem vive naquele corpo."),
            ("Segundo uma revisão de estudos publicada em 2015, a média do pênis em ereção fica em torno de 13 centímetros.", 1, "A revisão reuniu medições de até 15 mil homens, feitas por profissionais; a medida em ereção veio de um grupo menor, de cerca de 700. A maioria dos homens que se acha pequeno está dentro da média."),
            ("Existem pílulas, cremes e aparelhos que aumentam o pênis de forma comprovada.", 0, "Nenhum produto tem eficácia demonstrada. E a associação americana de urologia afirma que as cirurgias estéticas de aumento, como a injeção de gordura e o corte do ligamento, não se mostraram seguras nem eficazes."),
            ("Os corpos do pornô e das redes sociais são corpos comuns.", 0, "São corpos escolhidos, muitas vezes operados, depilados, iluminados e editados. Comparar o seu com eles é comparar a vida real com uma vitrine."),
            ("Cirurgia estética nos genitais tem riscos, e faltam dados de qualidade de que ela funciona.", 1, "Dor, sangramento, infecção e cicatriz estão entre as complicações. O colégio americano de ginecologistas orienta que a pessoa seja avisada disso antes de decidir."),
            ("Pôr silicone, fazer uma cirurgia íntima ou não mudar nada é decisão de cada pessoa; pressionar alguém a mudar o corpo é desrespeito.", 1, "Vale nos dois sentidos: ninguém deve ser empurrado para a cirurgia nem julgado por ter feito. O problema é a pressão, não a escolha."),
            ("Algumas pessoas nascem com características sexuais que não se encaixam nas definições típicas de masculino ou feminino.", 1, "São as pessoas intersexo: a variação pode estar nos cromossomos, nos hormônios, nas gônadas ou nos genitais. A ONU estima que sejam entre 0,05% e 1,7% da população."),
            ("Pessoas intersexo têm os dois órgãos genitais completos.", 0, "Isso não acontece em seres humanos. Por isso o termo hermafrodita, impreciso, caiu em desuso, e muita gente o considera ofensivo. O que existe são variações, muitas delas invisíveis por fora."),
        ]),
        dict(id="prevencao", title="Prevenção: gravidez e ISTs", lead="O que protege, o que não protege e o que quase ninguém conta.", items=[
            ("Tirar antes de gozar é um método seguro para evitar a gravidez.", 0, "No uso comum, cerca de uma em cada cinco pessoas que dependem só disso engravida em um ano. E não protege de nenhuma IST."),
            ("O líquido que sai antes da ejaculação pode engravidar.", 1, "Ele pode conter espermatozoides. É um dos motivos de o coito interrompido falhar tanto."),
            ("Dá para engravidar transando durante a menstruação.", 1, "É menos provável, mas possível: os espermatozoides sobrevivem alguns dias, e a ovulação pode vir cedo."),
            ("Dá para ter uma IST e não sentir nada.", 1, "Clamídia, HPV, HIV e outras podem ficar meses ou anos sem sintomas. Por isso o exame importa mais do que a aparência."),
            ("Sexo oral não transmite ISTs.", 0, "Transmite herpes, gonorreia, sífilis e HPV, entre outras. Camisinha e barreiras também valem para o sexo oral."),
            ("A camisinha protege da gravidez e da maioria das ISTs, mas não de todas igualmente.", 1, "Ela reduz muito o risco de HIV, gonorreia e clamídia. HPV e herpes passam também pela pele que a camisinha não cobre."),
            ("A pílula anticoncepcional protege contra ISTs.", 0, "A pílula só evita a gravidez. Contra ISTs, o que protege é a camisinha."),
            ("Qualquer lubrificante pode ser usado com a camisinha.", 0, "Os lubrificantes à base de óleo, como vaselina e óleo de massagem, enfraquecem o látex. Com camisinha, use os à base de água ou de silicone."),
            ("Uma pessoa com HIV em tratamento e com carga viral indetectável não transmite o vírus pelo sexo.", 1, "É o consenso indetectável igual a intransmissível, sustentado por grandes estudos e adotado pela Organização Mundial da Saúde e pelo UNAIDS."),
            ("Existem remédios que previnem a infecção pelo HIV, antes e depois da exposição.", 1, "A PrEP é tomada antes; a PEP, depois, e precisa começar em até 72 horas. As duas existem na rede pública de saúde do Brasil."),
            ("A pílula do dia seguinte é abortiva.", 0, "Ela age atrasando a ovulação. Segundo a Organização Mundial da Saúde, não interrompe uma gravidez que já começou."),
            ("Existe vacina contra o HPV, e ela vale para qualquer gênero.", 1, "A vacina previne os principais tipos de HPV ligados a verrugas genitais e a cânceres de colo do útero, pênis, ânus e garganta."),
            ("Só quem tem muitos parceiros pega IST.", 0, "Basta uma relação sem proteção com uma pessoa que tenha a infecção, muitas vezes sem saber."),
            ("Fazer exames de ISTs de tempos em tempos e contar o resultado ao parceiro é parte de transar com responsabilidade.", 1, "Exame em dia e conversa franca protegem os dois. Ter uma IST não é vergonha; esconder é que tira do outro a chance de escolher."),
            ("Pela aparência dá para saber se alguém tem uma IST.", 0, "Não dá. A maioria das infecções não aparece no corpo, e pessoas saudáveis e bonitas transmitem como quaisquer outras."),
            ("Lavar-se ou urinar depois do sexo evita gravidez e ISTs.", 0, "Não evita nenhuma das duas. Urinar depois pode, no máximo, ajudar a prevenir infecção urinária."),
        ]),
        dict(id="julgamento", title="Julgamento e preconceito", lead="O que a moral repete e a ciência não sustenta.", items=[
            ("Ser virgem depois dos 25 ou dos 30 é sinal de que há algo errado com a pessoa.", 0, "Não existe idade certa. Há quem comece cedo, tarde ou nunca, por escolha, por circunstância ou por orientação, e nada disso é defeito."),
            ("Virgindade é uma ideia social, não um fato médico.", 1, "Não há exame que a comprove nem uma definição única: cada cultura decide o que conta como primeira vez."),
            ("Quem teve muitos parceiros vale menos como pessoa ou como par.", 0, "O número de parceiros não mede caráter, capacidade de amar nem de ser fiel. O que mede é como a pessoa trata quem está com ela."),
            ("Ter um fetiche vivido com consentimento e sem prejudicar ninguém não é doença.", 1, "As classificações médicas atuais só falam em transtorno quando há sofrimento ou prejuízo para a própria pessoa, risco sério de lesão ou envolvimento de quem não consentiu."),
            ("Já ter tido uma fantasia com alguém da família de sangue é raríssimo.", 0, "É tabu, e por isso pouca gente conta. Numa pesquisa on-line com 4.175 adultos nos Estados Unidos, 20% disseram já ter tido essa fantasia, e 3%, com frequência. Fantasiar não é fazer: com menor de idade é abuso, sempre, e entre adultos a dependência e a autoridade dentro da família podem tirar a liberdade de dizer não.", [("Science of Fantasy (em inglês)", "https://sexualhealthalliance.com/justin-lehmiller-science-of-fantasy")]),
            ("Homem que gosta de ser penetrado é gay.", 0, "Prática não define orientação. Orientação é por quem a pessoa sente atração, não o que ela gosta de fazer."),
            ("Bissexuais são indecisos ou estão numa fase.", 0, "A bissexualidade é uma orientação estável, reconhecida pela pesquisa. Não é etapa a caminho de outra coisa."),
            ("Mulher que toma a iniciativa ou gosta de sexo casual não se dá ao respeito.", 0, "É o duplo padrão: o mesmo comportamento que é elogiado no homem vira motivo de julgamento na mulher."),
            ("Homem que recusa sexo tem algum problema.", 0, "Homens também têm dias sem vontade, limites e o direito de dizer não. Desejo não é obrigação de nenhum gênero."),
            ("A homossexualidade não é doença: a Organização Mundial da Saúde a retirou da lista de doenças em 1990.", 1, "A decisão é de 17 de maio de 1990, data que virou o dia internacional contra a homofobia."),
            ("Quem não sente interesse por sexo precisa de tratamento.", 0, "A assexualidade é uma orientação. Só faz sentido procurar ajuda quando a falta de desejo é uma mudança que incomoda a própria pessoa."),
            ("Contar aos amigos detalhes íntimos de alguém, ou espalhar com quem a pessoa ficou, é uma forma de desrespeito.", 1, "A intimidade foi dividida com você, não com o seu grupo. Expor o outro quebra a confiança que tornou aquilo possível."),
            ("Quem gosta de pornô, de brinquedos ou de se masturbar estando num relacionamento é porque o parceiro não basta.", 0, "O prazer sozinho e o prazer a dois não competem. Vira problema quando é escondido contra um combinado ou quando substitui o encontro."),
            ("Quem é recatado, quer pouco ou prefere o sexo simples é reprimido e precisa se soltar.", 0, "As pessoas são diferentes: umas mais reservadas, outras mais abertas. Nenhum dos dois jeitos é defeito, e ninguém deve ser empurrado para o outro."),
            ("O que adultos fazem com o próprio corpo, com consentimento e sem prejudicar ninguém, não cabe aos outros controlar.", 1, "Você pode não querer aquilo para si, e esse é um limite legítimo. Querer proibir ou envergonhar o outro já é controle."),
            ("Dá para ter a mente aberta com as escolhas dos outros sem querer as mesmas coisas para si.", 1, "Respeitar não é participar. Você pode manter os seus limites e, ao mesmo tempo, não julgar quem vive de outro jeito sem prejudicar ninguém."),
            ("Liberdade sexual quer dizer topar tudo.", 0, "Liberdade inclui o não. Quem se sente obrigado a topar tudo para ser moderno trocou uma regra por outra."),
            ("Liberdade sexual e responsabilidade andam juntas.", 1, "Poder escolher inclui cuidar de quem está com você: dizer a verdade, proteger a saúde dos dois e respeitar o não."),
        ]),
        dict(id="acordos", title="Acordos e traição", lead="O que foi combinado, dito ou não, e o que acontece quando alguém quebra.", items=[
            ("Ficar com outra pessoa num relacionamento que não permite isso é quebra de acordo, mesmo que não tenha significado nada.", 1, "O acordo era sobre o ato, não sobre o sentimento. O que pesa para quem foi traído é a quebra e a mentira."),
            ("Se o parceiro nunca descobrir, não fez mal a ninguém.", 0, "Fez: tirou dele a chance de decidir sobre a própria vida com a informação verdadeira, e pode ter posto a saúde dele em risco."),
            ("Relacionamento aberto é traição com outro nome.", 0, "A diferença é o consentimento informado de todos os envolvidos. Traição é o que se faz escondido contra o combinado."),
            ("Num relacionamento aberto vale tudo.", 0, "Relação aberta tem regras, muitas vezes mais explícitas do que as da monogamia. Quebrá-las também é traição."),
            ("O que conta como traição é igual para todo mundo.", 0, "Cada pessoa põe o limite num lugar: para uns é o beijo, para outros a conversa escondida. Por isso as regras precisam ser ditas, não presumidas."),
            ("Transar sem proteção com outra pessoa e depois com o parceiro, sem avisar, põe a saúde dele em risco sem que ele possa escolher.", 1, "Além da quebra de acordo, é uma decisão sobre o corpo do outro tomada sem ele."),
            ("Quem foi traído tem culpa, porque não deu atenção suficiente.", 0, "A insatisfação pode explicar a vontade. A escolha de mentir em vez de conversar ou terminar é de quem mentiu."),
            ("Sentir atração por outra pessoa de vez em quando significa que o amor acabou.", 0, "Sentir atração por outros é comum em qualquer relação. O que conta é o que se faz com ela, e se isso respeita o combinado."),
            ("Propor abrir a relação é legítimo; pressionar depois do não é coerção.", 1, "Propor é pôr um desejo na mesa. Insistir, punir ou ameaçar até o outro ceder transforma o acordo em imposição."),
            ("Ciúme é prova de amor.", 0, "Ciúme é uma emoção comum, que vem do medo de perder ou da ideia de posse. Vigiar, proibir e isolar não são amor: são controle, e são sinais de alerta."),
            ("Controlar a roupa, as amizades ou o passado sexual do parceiro é uma forma de cuidado.", 0, "É controle. Cuidar é querer o bem do outro; controlar é decidir por ele o que ele pode fazer com o próprio corpo e a própria vida."),
            ("Olhar o celular do parceiro escondido é um direito de quem ama.", 0, "É violação de privacidade e sinal de que a confiança já está quebrada. A saída é a conversa, não a vigilância."),
            ("Mentir sobre ser solteiro, sobre usar proteção ou sobre ter uma IST para conseguir sexo tira do outro o consentimento informado.", 1, "A pessoa disse sim a uma situação que não era a verdadeira. Em alguns países, mentiras assim têm consequência legal."),
        ]),
        dict(id="conversa", title="Conversa e inteligência emocional", lead="O que se diz antes, durante e depois.", items=[
            ("Quando existe amor, o outro sabe do que eu gosto sem eu precisar dizer.", 0, "Ninguém lê pensamento. Esperar adivinhação é o caminho mais curto para a frustração dos dois."),
            ("Casais que falam de sexo fora da cama costumam ter mais satisfação sexual.", 1, "Uma revisão de 2022, que reuniu 93 estudos, encontrou essa associação: falar do que gosta e do que não gosta anda junto com mais satisfação sexual e com a relação."),
            ("Dizer isso eu não gosto durante o sexo ofende e deve ser evitado.", 0, "É a informação mais útil que alguém pode receber. Dá para dizer com carinho, e de preferência junto com o que você gosta."),
            ("Perguntar depois se foi bom e se algo incomodou é cuidado, não insegurança.", 1, "A pergunta abre espaço para o que a pessoa não teve coragem de dizer na hora."),
            ("Ver o outro só como um meio de obter prazer, sem se importar com o que ele sente, é objetificar.", 1, "Objetificar é tratar uma pessoa como coisa: usar o corpo e ignorar a vontade, o prazer e os sentimentos de quem está ali."),
            ("Sentir desejo pelo corpo de alguém já é objetificar a pessoa.", 0, "Desejar o corpo de alguém faz parte da atração. Vira objetificação quando o corpo é tudo o que você enxerga e a pessoa deixa de contar."),
            ("No sexo casual não é preciso se importar com o que o outro sente.", 0, "Casual quer dizer sem compromisso, não sem consideração. Do outro lado continua havendo uma pessoa, com sentimentos e limites."),
            ("Sexo casual dispensa honestidade sobre o que cada um quer.", 0, "Sexo sem compromisso é legítimo. Deixar o outro acreditar numa coisa que você não pretende é falta de responsabilidade afetiva."),
            ("Prometer namoro ou dizer eu te amo só para conseguir sexo é manipulação.", 1, "O consentimento do outro foi dado com base numa mentira. É usar o sentimento de alguém como ferramenta."),
            ("Quem tem muita experiência não precisa perguntar: sabe o que o outro quer.", 0, "Cada pessoa é um corpo e uma história diferentes. Experiência de verdade é saber que precisa perguntar."),
            ("Sentir vergonha de falar de sexo é comum, e dá para aprender.", 1, "Quase ninguém foi ensinado a ter essa conversa. Ela melhora com a prática, como qualquer outra."),
            ("Combinar antes a camisinha, os limites e uma palavra de segurança tira a espontaneidade.", 0, "Combinar é o que permite se soltar: quem sabe onde estão os limites consegue relaxar dentro deles."),
            ("Reparar no corpo do outro (tensão, silêncio, ficar imóvel) e parar para perguntar faz parte do sexo bem feito.", 1, "Consentimento também se lê. Quando o corpo do outro muda, o certo é parar e perguntar, não torcer para que esteja tudo bem."),
            ("Cuidar do depois, com um carinho, uma conversa ou um copo d'água, importa, principalmente depois de práticas intensas.", 1, "O que acontece depois faz parte da experiência. Em práticas intensas, esse cuidado é combinado de antemão."),
        ]),
        dict(id="digital", title="Nudes, telas e aplicativos", lead="O que muda quando o sexo passa pelo celular.", items=[
            ("Compartilhar um nude que você recebeu, sem autorização, é crime em muitos países.", 1, "No Brasil é crime desde 2018, com pena maior quando quem divulga teve relação íntima com a vítima."),
            ("Quem mandou o nude assumiu o risco: a culpa do vazamento é de quem mandou.", 0, "Mandar para uma pessoa é confiar nela, não autorizar o mundo. A culpa é de quem divulgou."),
            ("Gravar o sexo sem a outra pessoa saber é uma lembrança inofensiva.", 0, "É registrar a intimidade de alguém sem consentimento. No Brasil é crime, mesmo que o vídeo nunca seja mostrado a ninguém."),
            ("Pedir nudes com insistência depois de um não é assédio.", 1, "Vale a mesma regra do mundo físico: depois do não, insistir é pressão."),
            ("Montagens e deepfakes sexuais com o rosto de pessoas reais são uma forma de violência, mesmo sendo falsos.", 1, "O dano à pessoa é real: exposição, humilhação e chantagem. Vários países já tratam isso como crime."),
            ("Usar um aplicativo de inteligência artificial para tirar a roupa de alguém numa foto é inofensivo, desde que a imagem fique só com você.", 0, "É criar uma imagem sexual de uma pessoa real sem o consentimento dela, e a violação está em fazer, não só em divulgar. No Brasil, a montagem que põe alguém em cena de nudez é crime desde 2018."),
            ("Guardar ou compartilhar imagem sexual de menor de 18 anos é crime, mesmo que o próprio adolescente tenha enviado.", 1, "No Brasil é crime mesmo nesse caso, e a maioria dos países pune até a simples posse. Quem recebe não deve repassar: o certo é denunciar e apagar."),
            ("Dar match num aplicativo de namoro é consentir com sexo no encontro.", 0, "Match é interesse em conversar. O consentimento se dá pessoalmente, na hora, e pode não vir."),
            ("Ameaçar divulgar imagens íntimas para conseguir algo é crime, e o caminho é guardar as provas e denunciar.", 1, "É a chamada sextorsão. Ceder costuma aumentar as exigências; guardar as mensagens e procurar a polícia é o que protege."),
        ]),
        dict(id="outros", title="Quando é com os outros", lead="O que você faz quando não é com você: falam mal do seu par, expõem alguém, um amigo passa do limite.", items=[
            ("Quando um amigo fala mal do corpo ou da vida sexual do seu par e você fica calado para não criar clima, você ficou neutro.", 0, "O silêncio costuma ser lido como concordância. Dá para discordar sem brigar: uma frase simples, como não fala assim dela, ou dele, já muda a conversa."),
            ("Quando alguém fala mal do seu par, só existem duas saídas: concordar ou brigar.", 0, "Existe o diálogo: perguntar o que a pessoa viu, discordar com calma e separar a fofoca do alerta. Lealdade não exige briga, e não combina com aprovar."),
            ("Quando alguém de confiança avisa que o seu par te trata mal, vale ouvir antes de sair em defesa.", 1, "Quem está de fora às vezes enxerga o que a paixão esconde. Ouvir não é concordar: é conferir. O Ficar ou ir? ajuda a pesar."),
            ("Mostrar aos amigos o nude que o seu par te mandou é sinal de confiança entre amigos.", 0, "A foto foi confiada a você, não ao grupo. Mostrar quebra essa confiança e, em muitos países, é crime."),
            ("Quando alguém mostra a foto íntima de outra pessoa, o certo é não olhar, não repassar e dizer que aquilo não se faz.", 1, "Quem olha e ri vira plateia, e é a plateia que dá valor ao vazamento. Recusar é o que interrompe a corrente."),
            ("Rir quando chega um nude vazado no grupo não faz mal a ninguém: quem errou foi quem vazou.", 0, "Quem vazou errou primeiro, mas cada risada e cada repasse aumentam o dano à pessoa exposta."),
            ("Avisar alguém de que uma foto íntima dessa pessoa está circulando é ajudar, mesmo sendo uma conversa difícil.", 1, "Quanto antes a pessoa sabe, antes consegue pedir a remoção, guardar as provas e denunciar. Avise com cuidado e sem repassar a imagem."),
            ("Ver um amigo insistindo com alguém que bebeu demais e não fazer nada é respeitar a vida dele.", 0, "É deixar uma violência acontecer. Dá para intervir sem confronto: chamar o amigo de lado, perguntar à pessoa se está tudo bem, levá-la até os amigos dela ou pedir ajuda a quem trabalha no lugar."),
            ("Chamar a atenção de um amigo que passou do limite com alguém é trair a amizade.", 0, "É o contrário: amigo é quem diz o que os outros não vão dizer. Quem cala protege o erro, não o amigo."),
            ("Quando alguém conta que sofreu violência sexual, ajuda perguntar que roupa usava ou por que foi até lá.", 0, "Essas perguntas põem a culpa em quem sofreu. O que ajuda é acreditar, ouvir sem pressa e perguntar do que a pessoa precisa."),
            ("Espalhar que alguém é fácil, rodado ou virgem é uma fofoca inofensiva.", 0, "É expor a intimidade de alguém para diminuir essa pessoa. A vida sexual de cada um não é assunto público, seja ela muita, pouca ou nenhuma."),
            ("Depois do término, a intimidade do ex continua sendo dele: contar segredos ou mostrar fotos segue sendo errado.", 1, "O fim da relação não cancela a confiança com que aquilo foi dividido. Expor um ex por raiva é uma das formas mais comuns de vazamento."),
            ("Piada sobre forçar alguém é só humor e não muda nada.", 0, "Piadas assim tratam a violência como coisa pequena. Pesquisas sobre humor sexista indicam que ele aumenta a tolerância à discriminação em quem já tem preconceito."),
        ]),
    ],
    t=dict(
        start_title="Antes de começar", parts="Quais temas você quer abrir?", count="{n} afirmações", time="cerca de {m} min",
        mode_title="Qual versão você quer fazer?", short_name="Versão curta", full_name="Versão completa",
        short_text="As afirmações mais importantes de cada tema: o essencial sobre consentimento, respeito, prazer, corpo e prevenção.",
        full_text="Todas as afirmações. Você escolhe os temas e pode fazer aos poucos, um tema de cada vez.",
        to_full="Continuar na versão completa", to_full_text="O que você já respondeu fica guardado: faltam só as outras afirmações.",
        versions="São duas versões: a curta, com as {s} afirmações mais importantes, leva cerca de {sm} minutos; a completa, com as {n}, cerca de {fm} minutos.", start="Começar", group_of="Tema {i} de {n}",
        right="Certo.", wrong="Errado.", dunno="Agora você sabe.", is_true="É verdade.", is_myth="É mito.", confirm="Confirmar", confirmed="As respostas marcadas foram confirmadas, e as explicações estão logo acima. Para seguir, use o botão de novo.", see="Ver o resultado",
        saved="Você fez este teste em {date}: {c} de {n} certas.", view="Ver o resultado", again="Refazer o teste",
        result_title="{c} de {n} certas", answered="Você respondeu {a} de {n} afirmações.", bar_title="Acertos por tema",
        levels=["Você aprendeu no improviso, como quase todo mundo. Agora tem a lista do que rever, e ela vale mais do que a nota.",
                "Você tem uma base, com lacunas importantes. Os temas com menos acertos são por onde começar.",
                "Boa base. O que você errou está logo abaixo, e são poucas coisas para ajustar.",
                "Você está bem informado. Saber não basta: o que conta é praticar o consentimento, a conversa e o cuidado."],
        believed="Mitos em que você acreditava", doubted="Verdades que você tomou por mito", unknown="O que você não sabia",
        none_wrong="Nenhum erro nos temas que você abriu.", empty="Você não respondeu nenhuma afirmação.",
        next_title="Para continuar", next=[("limits", "Limites", "o que conta como traição para você, item a item."), ("spark", "Manter a Chama", "o que os dois querem, sem ninguém precisar propor primeiro."),
                                            ("selfdiscover", "Autodescoberta", "a régua de Educação sexual e as outras réguas de quem você é no sexo."), ("glossary", "Glossário", "os termos usados aqui, um por um.")],
        share_btn="Baixar imagem", share_title="Mitologia Sexual: {p}% de acertos", line="{c} de {n} certas. Mais forte em {best}; para rever, {worst}.",
    ),
)
MYTHS["n"] = sum(len(t["items"]) for t in MYTHS["themes"])
MYTHS["lead"] = MYTHS["lead"].replace("{n}", str(MYTHS["n"]))
assert len(MYTHS["themes"]) == 12

GLOSSARY += [
    ("sexualidade", "Importunação sexual", "Praticar ato libidinoso contra alguém sem o consentimento da pessoa, como passar a mão ou se esfregar. No Brasil é crime desde 2018.", "myths"),
    ("sexualidade", "Coerção sexual", "Conseguir sexo por pressão, insistência depois do não, chantagem, ameaça ou culpa. Mesmo sem força física, o sim não é livre. Linha vermelha já na primeira vez.", "myths"),
    ("sexualidade", "Stealthing", "Tirar a camisinha escondido durante o sexo. Viola o consentimento, que valia para o sexo protegido.", "myths"),
    ("sexualidade", "Não concordância da excitação", "O corpo pode responder (ereção, lubrificação) sem que a pessoa deseje ou consinta. Resposta do corpo não é consentimento.", "myths"),
    ("sexualidade", "Disparidade do orgasmo", "Em relações entre homem e mulher, elas têm orgasmo com menos frequência do que eles. Os estudos apontam para o roteiro centrado na penetração, não para o corpo.", "myths"),
    ("sexualidade", "Desejo responsivo", "O desejo que aparece depois do estímulo, em vez de vir do nada. Tão normal quanto o desejo espontâneo.", "myths"),
    ("sexualidade", "Indetectável = intransmissível", "Quem vive com HIV, está em tratamento e mantém a carga viral indetectável não transmite o vírus pelo sexo.", "myths"),
    ("sexualidade", "PrEP e PEP", "Remédios que previnem a infecção pelo HIV: a PrEP é tomada antes da exposição; a PEP, depois, em até 72 horas.", "myths"),
    ("mecanismos", "Objetificação", "Tratar uma pessoa como coisa: enxergar o corpo e ignorar a vontade, o prazer e os sentimentos. Desejar o corpo de alguém não é objetificar; reduzir a pessoa a ele é.", "myths"),
    ("mecanismos", "Responsabilidade afetiva", "Ser honesto sobre o que você quer e cuidar do efeito das suas escolhas em quem está com você, também no sexo casual.", "myths"),
]

# ---------------------------------------------------------------------------
# Tempo e versões (2026-11-28): tempo aproximado em todos os testes; versão curta nos testes grandes
# ---------------------------------------------------------------------------
UI.update(
    time_about="cerca de {m} min", answers_n="{n} respostas",
    ver_title="Qual versão você quer fazer?", ver_short="Versão curta", ver_full="Versão completa", ver_to_full="Continuar na versão completa",
    lm_short_text="As situações que melhor mostram onde cada um põe o limite, em todos os grupos.", lm_full_text="As cem situações, grupo por grupo.",
    bl_short_text="Os itens essenciais de cada grupo. O que você responder fica guardado se depois quiser a versão completa.", bl_full_text="Todos os itens das partes que você abrir.",
)
PAGES["versions_items"] = "São duas versões: a curta, com os {s} itens essenciais (cerca de {sm} minutos), e a completa, com os {n} (cerca de {fm} minutos)."
UI.update(chart_radar="Gráfico circular", chart_bars="Gráfico em barras", sl_levels="Cada propriedade vai de 1 a 5. No gráfico circular, cada anel é um nível.")

# ---------------------------------------------------------------------------
# Mais gostos (2026-11-28). Sempre no FIM de cada lista: as escolhas guardadas e o link do Teste de Casal usam a posição.
# ---------------------------------------------------------------------------
_T = {k: lst for k, _, lst in TASTES}
_T["viagem"] += ["locais históricos", "enoturismo", "astroturismo", "peregrinação", "ecoturismo", "cruzeiro", "voluntariado", "intercâmbio", "luxo", "econômica", "staycation", "bate-volta", "solo", "em grupo"]
_T["comida"] += ["fast-food", "slow food", "cafés", "alta gastronomia", "petiscos", "bufê", "delivery", "latina", "árabe", "indiana", "asiática", "francesa", "comida afetiva"]
_T["cultura"] += ["séries e TV", "dança", "quadrinhos", "stand-up", "espiritualidade"]
_T["filme"] += ["fantasia", "musical", "histórico", "guerra", "faroeste", "anime", "comédia romântica", "biografia"]
_T["lazer"] += ["ler", "artesanato", "jardinagem", "filmes e séries", "compras", "encontros com amigos", "caminhada", "meditação", "yoga", "acampar"]
_T["ambiente"] += ["clima ameno", "sol", "chuva", "neve", "brisa", "ar livre", "dentro de casa", "floresta", "beira d'água", "lugares cheios", "lugares vazios", "tudo arrumado", "aconchego", "música ao fundo"]
UI.update(chart_sliders="Réguas", chart_prefs="Preferências", sd_prefs_title="Do que eu gosto",
          sd_legend="A marca escura é onde a sociedade presume; o ponto rosa é onde eu estou; a faixa clara é a variabilidade.")

# Autodescoberta (2026-11-28): rótulo da marca na régua e mais três gostos (sempre no FIM de cada lista).
UI.update(presumed_mark="presumido")
_T = {k: lst for k, _, lst in TASTES}
_T["cultura"] += ["ética", "filosofia", "internet"]
_T["filme"] += ["crime e máfia"]

# ---------------------------------------------------------------------------
# Bloco "mande para alguém fazer" abaixo de cada teste (2026-11-28)
# ---------------------------------------------------------------------------
PAGES["share_tool"] = dict(
    title="Mande para alguém fazer também",
    text="Escolha por onde enviar. Vai só o endereço desta página: as suas respostas ficam no seu aparelho e não vão junto.",
    pair="Para comparar respostas a dois, use o link que o próprio teste gera no final.",
    email="E-mail", more="Mais opções")
PRIVACY["sections"].insert(2, ("Os botões de compartilhar", [
    "Abaixo de cada teste há botões para mandar a página a outra pessoa por WhatsApp, Telegram, Facebook, X ou e-mail. São links comuns: nada é carregado dessas empresas ao abrir a página e nada é enviado até você clicar.",
    "Ao clicar, o aplicativo ou a rede que você escolheu recebe o endereço da página e um texto de apresentação, nunca as suas respostas. A partir daí vale a política de privacidade de cada serviço."], []))
PRIVACY["updated"] = "Atualizada em 26 de dezembro de 2026."

# ---------------------------------------------------------------------------
# Avisos (2026-12-05): o geral vai no Sobre (#notice), resumido na home e no llms; cada teste tem o seu, logo abaixo da ferramenta.
# Cada bloco do geral: (título, [parágrafos], [itens de lista]).
# ---------------------------------------------------------------------------
NOTICE = dict(
    title="Aviso importante", lead="Leia antes de usar os testes.",
    label="Aviso", more="Aviso completo e canais de ajuda", footer="Aviso",
    home=("O site é conteúdo de educação e de reflexão, para adultos. Não é diagnóstico e não substitui psicólogo, sexólogo, médico nem advogado: "
          "se você precisa de ajuda, procure um profissional. Em caso de violência ou de relacionamento abusivo, procure ajuda e denuncie: "
          "no Brasil, ligue 180, ou 190 em emergência."),
    blocks=[
        ("O que o site é", ["The Love Theory é conteúdo de educação e de reflexão sobre amor, relacionamentos e sexualidade, feito para adultos. "
                            "Os testes devolvem o que você mesmo respondeu, de forma organizada. Não são instrumentos clínicos validados, e os resultados não são diagnóstico, laudo nem prova de nada."], []),
        ("O que o site não é", ["Nada aqui é aconselhamento psicológico, médico, sexológico ou jurídico, e nada aqui substitui o atendimento de um profissional. "
                                "O site não conhece a sua história e não pode dizer o que você deve fazer com a sua vida ou com o seu relacionamento."], []),
        ("Quando procurar um profissional", [], [
            "Sofrimento emocional que não passa: psicólogo ou psiquiatra.",
            "Conflitos que se repetem no casal: terapeuta de casal. Se há medo, controle ou violência, procure antes, sem o par, um serviço de atendimento a vítimas.",
            "Dificuldades sexuais, dor, ou dúvidas sobre desejo e prazer: médico ou sexólogo.",
            "Prevenção, contracepção, infecções e exames: profissional de saúde.",
            "Separação, guarda, pensão, medida protetiva: advogado ou Defensoria Pública."]),
        ("Violência e relacionamento abusivo", ["Agressão, ameaça, humilhação constante, controle do seu dinheiro, do seu celular ou de com quem você fala, e sexo sem consentimento "
                                                "são violência, não problema de casal. Não espere um teste confirmar: procure ajuda e denuncie."], [
            "Ligue 180: Central de Atendimento à Mulher, 24 horas, gratuito. Orienta e recebe denúncias.",
            "Ligue 190: Polícia Militar, em perigo imediato.",
            "Disque 100: violações de direitos humanos, incluindo violência contra crianças, adolescentes, idosos, pessoas com deficiência e pessoas LGBTQIA+.",
            "Delegacia da Mulher, ou qualquer delegacia, para registrar a ocorrência e pedir medida protetiva.",
            "Se você presencia ou sabe de violência contra outra pessoa, também pode denunciar por esses canais.",
            "O 180 também atende por WhatsApp, (61) 9610-0180, e o Disque 100 por WhatsApp, (61) 99611-0100.", "Em Portugal: 800 202 148, linha de apoio a vítimas de violência doméstica, 24 horas, gratuita, ou SMS 3060; APAV, 116 006, dias úteis, das 8h às 23h; 112 em emergência.", "O uso do celular e do computador pode ser vigiado. Se a pessoa tem acesso ao seu aparelho, use outro.", "Fora do Brasil, procure os serviços de emergência e os canais de ajuda do seu país."]),
        ("Se você pensa em se machucar", ["Fale com alguém agora. O CVV atende pelo 188, 24 horas, de graça, e também por chat em cvv.org.br. "
                                          "Em emergência, ligue para o SAMU (192) ou vá a um pronto-socorro. Em Portugal: 1411, Linha Nacional de Prevenção do Suicídio, 24 horas, gratuita; 112 em emergência."], []),
        ("Sexo: consentimento, saúde e lei", ["O conteúdo sexual é para maiores de 18 anos. Nenhuma prática citada é recomendação ou incentivo. "
                                              "Toda prática exige o consentimento livre de todos os envolvidos, que pode ser retirado a qualquer momento, e cuidado com a saúde. "
                                              "As leis mudam de país para país: informe-se sobre a do lugar onde você está."], []),
        ("Responsabilidade", ["O conteúdo é oferecido como está, para fins educativos. O que você faz com ele, e as decisões que toma a partir dele, são escolha e responsabilidade suas. "
                              "Apesar do cuidado na revisão, pode haver erros ou informação desatualizada."], []),
    ],
    tools=dict(
        scale="A Escala do Amor é um retrato do que você sente hoje, feito com as suas próprias respostas. Não avalia a outra pessoa, não diz se a relação é saudável e não substitui acompanhamento psicológico. Se o que apareceu aqui preocupa você ou faz sofrer, converse com um psicólogo.",
        couple="O Teste de Casal mostra onde as respostas de vocês diferem. Não diz quem tem razão e não substitui terapia de casal: se as diferenças viram briga constante, procurem um terapeuta de casal. Se há medo, controle, ameaça ou agressão, isso não é assunto para teste: procure ajuda pelo 180, ou pelo 190 em emergência.",
        selflove="O Autoamor não mede autoestima e não diagnostica depressão, ansiedade nem qualquer transtorno. Se a tristeza, a culpa ou a autocrítica são constantes e atrapalham a sua vida, procure um psicólogo ou um psiquiatra. Se você pensa em se machucar ou em tirar a própria vida, ligue agora para o CVV (188, 24 horas, gratuito) ou vá a um pronto-socorro. Em Portugal: 1411, Linha Nacional de Prevenção do Suicídio, 24 horas, gratuita; 112 em emergência.",
        selfdiscover="A Autodescoberta é um exercício de reflexão. Não diagnostica nada e não define a sua orientação sexual, a sua identidade de gênero nem qualquer outro rótulo: quem diz quem você é, é você. Se essas questões trazem sofrimento, procure um psicólogo de sua confiança. Se você sofre rejeição ou violência por causa delas, o Disque 100 recebe denúncias.",
        stay="O Ficar ou ir? organiza as suas razões. Ele não decide por você e não é aconselhamento psicológico nem jurídico. Separação, guarda de filhos, moradia e dinheiro pedem um advogado ou a Defensoria Pública, e um psicólogo ajuda a atravessar o processo. Se há violência, ameaça ou controle, a prioridade é a sua segurança: ligue 180, ou 190 em emergência.",
        limits="Os Limites servem para conversar sobre acordos entre adultos. O resultado não diz o que é certo, não prova traição e não vale como acordo jurídico. Limite é o que se combina, não o que se impõe: se a outra pessoa controla com quem você fala, o seu celular, o seu dinheiro ou a sua roupa, isso é sinal de relacionamento abusivo, e o 180 orienta.",
        spark="O Manter a Chama é uma lista de ideias para adultos, e nada nela é recomendação. Só vale o que todos os envolvidos querem, e qualquer pessoa pode mudar de ideia a qualquer momento. Dificuldades sexuais que persistem, como dor ou falta de desejo, pedem um médico ou um sexólogo; conflitos que se repetem, um terapeuta de casal. A lista não substitui nenhum deles. Se você diz sim por medo ou por pressão, isso é violência, não preferência: ligue 180, sem o par, antes de qualquer terapia de casal.",
        lovelist="Antes de Partir: Amor é uma lista de desejos, não um padrão do que um relacionamento precisa ter. Não ter vivido um item não é falha, e nenhum item vale como conselho para a sua vida. Se a solidão ou a comparação com os outros trazem sofrimento, um psicólogo pode ajudar.",
        sexlist="Antes de Partir: Sexo é uma lista para adultos, e nenhum item é recomendação ou incentivo. Toda prática exige o consentimento de todos os envolvidos, que pode ser retirado a qualquer momento, além de cuidado com a saúde e respeito à lei do lugar onde você está; a escolha e o risco são de quem pratica. Dúvidas de saúde sexual são assunto para um médico, e dificuldades sexuais, para um sexólogo. Se alguém forçou ou pressionou você a um ato sexual, isso é violência: procure ajuda pelo 180 ou pelo Disque 100, ou pelo 190 em emergência.",
        myths="A Mitologia Sexual é educação sexual em linhas gerais. Não é orientação médica, psicológica nem jurídica: as leis mudam de país para país, e as explicações resumem assuntos que têm exceções. Para sintomas, prevenção, contracepção e exames, consulte um profissional de saúde; para um caso concreto de lei, um advogado ou a Defensoria Pública. Se você sofreu violência sexual, a culpa não é sua: procure atendimento de saúde o quanto antes e ligue 180 ou Disque 100.",
        myflags="Uma flag é um sinal para observar. Não é diagnóstico da outra pessoa e, sozinha, não prova abuso. Vários sinais vermelhos juntos, ou medo de quem está com você, pedem ajuda de verdade: converse com um psicólogo e, se há ameaça, controle ou agressão, ligue 180, ou 190 em emergência.",
    ),
)
