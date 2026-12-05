# nome: (pesquisa, incluir regex, excluir regex, medida)
# medida: ("kg",x) usa €/kg ; ("L",x) usa €/L ; ("un",n) preço da embalagem × n
S={
"Maçãs":("maçã","ma[cç][aã]","sumo|compota|vinagre|chips|desidrat|pur[eé]|bolo|tarte|cidra|snack|barra|iogurte",("kg",2)),
"Laranjas":("laranja","laranja","sumo|compota|chocolate|bolo|néctar|nectar|bebida|doce|gelado|refrigerante",("kg",2)),
"Peras":("pera rocha","pera","sumo|néctar|nectar|compota|pur[eé]|calda",("kg",1.5)),
"Kiwis":("kiwi","kiwi","sumo|néctar",("kg",1)),
"Bananas":("banana","banana","chips|bolo|pur[eé]|iogurte|batido|leite|desidrat|snack|barra|papa",("kg",1)),
"Limões":("limão","lim[aã]o","sumo|chá|cha |refrigerante|gelado|bolo|água|agua|tarte|iogurte|lim[aã]o-?verde|lima",("kg",0.6)),
"Abacates":("abacate","abacate","guacamole|óleo|oleo|creme",("kg",0.8)),
"Batata-doce":("batata doce","batata.doce","chips|frita|pur[eé]|palha",("kg",1.5)),
"Batatas":("batata","batata","doce|chips|frita|pur[eé]|palha|congelad|aperitivo|snack|sopa|pala",("kg",2)),
"Cebolas":("cebola","cebola","frita|crocante|sopa|congelad|picada|doce de|chalota|nova|roxa em p|pó|po$",("kg",2)),
"Alho":("alho","alho","francês|frances|pó|po$|picado|pasta|molho|maionese|pão|pao|negro|congelad|granulado",("un",1)),
"Cenouras":("cenoura","cenoura","sumo|ralada|baby|bolo|sopa|congelad|pur[eé]",("kg",2)),
"Tomate":("tomate","tomate","polpa|pelado|ketchup|molho|seco|concentrado|sumo|cherry|cereja|pizza|frito|triturado|passata|sopa|gaspacho|lata|pasta",("kg",1.5)),
"Alface ou rúcula":("alface","alface|r[uú]cula|salada","",("un",2)),
"Espinafres frescos":("espinafres","espinafre","congelad|ultracongel|creme|sopa|pur[eé]|massa",("un",1)),
"Pepino":("pepino","pepino","conserva|vinagre|picles|pickles|creme",("kg",0.6)),
"Pimentos":("pimento","pimento","assado|conserva|frasco|doce|lata|molho|pasta|piment[aã]o|recheado|massa|congelad|pó",("kg",0.6)),
"Courgettes":("courgette","courgette|curgete","congelad|espiral|esparguete|sopa|pur[eé]",("kg",1)),
"Brócolos":("brócolos","br[oó]colo","congelad|ultracongel|sopa|pur[eé]|creme|massa|hamb",("kg",1)),
"Couve-flor":("couve flor","couve.flor","congelad|ultracongel|arroz|sopa|pur[eé]|gratinad|creme",("un",1)),
"Cogumelos":("cogumelos frescos","cogumelo","lata|conserva|frasco|congelad|desidrat|molho|creme|sopa|risotto|seco|laminado em",("un",2)),
"Abóbora":("abóbora","ab[oó]bora","sopa|pur[eé]|creme|doce|sementes|congelad|massa|chila|compota",("kg",1)),
"Pão de centeio ou integral 100%":("pão integral","p[aã]o","",("un",2)),
"Pão integral para congelar":("pão de mistura integral","p[aã]o","",("un",1)),
"Flocos de aveia":("flocos de aveia","aveia","bebida|barra|bolacha|iogurte|papa|granola|muesli|cereal|instant|farinha",("kg",1)),
"Cereais do miúdo":("cereais infantis","cereais|chocapic|estrelitas|cheerios|corn flakes|flakes|nestl[eé]","papa|barra|bolacha",("un",1)),
"Tofu firme":("tofu","tofu","fumado|sticks|panado|hamb|salsicha|nuggets|almôndega|almondega|molho|seda|marinado|caril|refeição|refeicao|bolonhesa|salteado|wok",("un",4)),
"Tofu fumado":("tofu fumado","tofu.*fumado|fumado.*tofu","",("un",2)),
"Salmão (postas)":("salmão posta","salm[aã]o","fumado|lata|patê|pate|hamb|panado|sushi|refeição|lombo de bacalhau|congelad|pasta|creme|bolo|salada|massa|tártaro|tartaro|wrap|sandes",("kg",0.8)),
"Pescada congelada":("pescada congelada","pescada","panad|filete panado|refeição|hamb|douradinh|nuggets|bolinhos|arroz|fresca",("kg",1)),
"Bacalhau demolhado congelado":("bacalhau demolhado congelado","bacalhau","bolinho|pastel|pasteis|desfiado à|bras|br[aá]s|refeição|com natas|natas|espiritual|pataniscas|lascas|seco|salgado|patê|pate|gomes|lagareiro|zé do pipo",("kg",1)),
"Douradas ou robalos (1.ª semana)":("dourada","dourada","congelad|filete|refeição|lombo",("kg",0.8)),
"Atum em lata":("atum em azeite","atum","fresco|posta|salada|patê|pate|sandes|massa|refeição|molho|bife|tártaro|congelad|wrap|sushi|creme",("un",6)),
"Sardinhas em lata":("sardinhas em azeite","sardinha","fresca|congelad|patê|pate|refeição|assada|grelhada",("un",4)),
"Douradinhos de peixe":("douradinhos","douradinh|filetes? de peixe panad|palitos de peixe","",("un",1)),
"Peito de frango":("peito de frango","peito.*frango|frango.*peito","fumado|fiambre|panado|nuggets|cozido|grelhado|assado|salsicha|hamb|refeição|ração|racao|wrap|sandes|salada|desfiado|lasanha|empada|massa|caril|tikka|tiras|panad|cordon|kebab|natas|congelad|fatias|fatiado|bifanas|espetada",("kg",1)),
"Carne picada de vaca":("carne picada vaca","picad","porco|frango|peru|mista|lasanha|bolonhesa|empada|refeição|almôndega|almondega|hamb|congelad|pastel|rissol|soja|vegetal|veg",("kg",0.5)),
"Bifes de peru":("bifes de peru","peru","fiambre|panado|salsicha|fumado|nuggets|hamb|picad|refeição|peito fatiado|fatias|fatiad|cozido|congelad|almôndega|rolo",("kg",0.6)),
"Fiambre de peru":("fiambre de peru","fiambre","porco|frango",("un",2)),
"Salsichas de frango":("salsichas frango","salsicha","porco|peru|vegetal|veg|tofu",("un",1)),
"Lombo de porco":("lombo de porco","lombo","bacalhau|salmão|salmao|atum|fumado|fiambre|panado|congelad|refeição|vaca|novilho|peru|frango|assado|fatiado|presunto|marinado",("kg",0.6)),
"Leite meio-gordo":("leite meio gordo 1l","leite","chocolate|achocolatado|condensado|pó|po$|morango|baunilha|caf[eé]|creme|creme|aveia|soja|amêndoa|amendoa|arroz|bebida|sem lactose|infantil|crescimento|evaporado|fermentado|kefir|magro|gordo [^m]|bolacha|iogurte|pack de 6|6x|6 x",("L",10)),
"Iogurte grego natural sem açúcar":("iogurte grego natural","grego","açucarado|acucarado|morango|frutos|mel|baunilha|cereais|coco|limão|lim[aã]o|stracciatella|manga|framboesa|ananás|ananas|pêssego|pessego|cereja|chocolate|bolacha|figo|amora|maracuj|caramel|banana|ma[cç][aã]|kiwi|pera|aveia|granola|frutos vermelhos",("un",3)),
"Iogurtes do miúdo":("iogurte infantil","iogurte|danoninho|petit|yoco|yogurt","grego|natural sem|bebida",("un",2)),
"Ovos":("ovos classe m 12","ovo","chocolate|páscoa|pascoa|codorniz|claras|cozid|mexid|omelete|massa|bolacha|maionese|pó|po$|doce|moles|6 un|6un|meia",("un",3)),
"Queijo flamengo fatiado":("queijo flamengo fatias","flamengo","ralado|bola|barra|peça|peca|cubos|light|magro|bloco",("un",2)),
"Queijo fresco":("queijo fresco","queijo fresco|fresco","requeij|batido|mozzarella|ricota|burrata|fiambre|creme|ralado|pastel|tarte|light|magro|cubos|fatias|cabra|ovelha|barra",("un",3)),
"Manteiga":("manteiga com sal","manteiga","amendoim|amêndoa|amendoa|cacau|alho|ervas|bolacha|bolo|croissant|biscoito|margarina|vegetal|caju|avelã|avela|pastel|massa|pipocas|clarificada|ghee|sem sal",("un",1)),
"Mozzarella ralada":("mozzarella ralada","mozzarella|mozarela","fresca|bola|burrata|pizza|mini|bolinhas|cereja|fatias|fatiad|light|peça|vegan|vegetal",("un",1)),
"Kefir natural":("kefir natural","kefir","morango|frutos|manga|baunilha|framboesa|mirtilo|banana|ananás|ananas|cereja|limão|coco|pêssego|pessego|amora|kiwi|maracuj|mel|lim[aã]o|cacau|chocolate|figo",("un",2)),
"Bebida de soja sem açúcar":("bebida soja sem açúcar","soja","molho|tofu|rebentos|feij|lecitina|natas|iogurte|sobremesa|chocolate|baunilha|caf[eé]|nuggets|hamb|proteína|proteina|grão|grao|texturizada|edamame|cacau|morango|óleo|oleo|creme",("L",4)),
"Arroz integral":("arroz integral","arroz","bolacha|bolachas|galet|tostad|bebida|farinha|papa|crepes|snack|leite|creme|pudim|vinagre|cereais|tufado|pronto|cozido|micro|refeição|salada|chips|wok|sushi|massa",("kg",2)),
"Massa integral":("massa integral","massa|esparguete|fusilli|penne|macarr|tagliatelle|espirais|lacinhos|farfalle|cotovelos","lasanha|recheada|fresca|ravioli|tortellini|massa folhada|quebrada|pizza|massa de|bolo|refeição|sopa|instant|caril|salada|noodles|pronta|sem gl|lentilha|grão|grao|ervilha|feij",("un",3)),
"Massinhas para sopa":("massinhas sopa","massinha|aletria|estrelinha|letra|pevide|cotovelinho|cabelinho|meadas|massa","lasanha|esparguete|fusilli|penne|recheada|fresca|refeição|instant|noodles",("un",1)),
"Grão-de-bico":("grão de bico cozido","gr[aã]o","seco|farinha|húmus|humus|hummus|snack|chips|massa|tostado|crocante|hamb|salada|refeição|congelad|caril|falafel|pasta",("un",3)),
"Feijão":("feijão cozido frasco","feij[aã]o","seco|verde|congelad|refeição|chili|feijoada|salada|massa|sopa|preto em grão crocante|pasta|hamb|frade seco|mungo seco",("un",3)),
"Lentilhas":("lentilhas","lentilha","cozid|frasco|lata|massa|snack|chips|sopa|hamb|refeição|salada|caril|dal|farinha|bebida|crocante|vermelha cozida|pasta",("kg",1)),
"Quinoa":("quinoa","quinoa|quinua","bebida|snack|barra|bolacha|refeição|salada|massa|hamb|flocos|tufad|cozid|pronta|micro|mistura|farinha|chips",("kg",0.5)),
"Polpa de tomate":("polpa de tomate","polpa","ketchup|pizza|fruta|molho|manga|maracuj|ananás|framboesa|morango|pêssego|pessego|goiaba|coco|açaí|acai|caju|congelad",("un",3)),
"Azeite":("azeite virgem extra","azeite","spray|atum|sardinha|cavala|polvo|bacalhau|tempero|alho|ervas|lim[aã]o|piri|malagueta|aromatizado|com|bolacha|batata|chips|azeitona|tostas|pão|pao|5 l|3 l|5l|3l|2 l|2l|0,5|500 ?ml|250|750|0,75|0,25|garrafão",("L",1)),
"Nozes e amêndoas":("miolo de noz","noz|nozes|am[eê]ndoa","bebida|leite|bolacha|barra|chocolate|cobert|creme|manteiga|pasta|mel|bolo|iogurte|farinha|óleo|oleo|torta|granola|muesli|cereais|caju|avelã|pecan|macadâmia|pistácio|amendoim|moscada",("kg",0.5)),
"Sementes de chia ou linhaça":("sementes de chia","chia|linha[cç]a","bebida|bolacha|barra|pão|pao|iogurte|pudim|granola|muesli|cereais|óleo|oleo|farinha|tostas|snack|massa",("un",1)),
"Manteiga de amendoim 100%":("manteiga de amendoim","amendoim","bolacha|chocolate|barra|snack|cobert|torrado|salgado|descascado|caramel|com mel|iogurte|óleo|oleo|gelado|cereais|granola|bombom|m&m|snickers|reese|pó|po$",("un",1)),
"Azeitonas":("azeitonas","azeitona","recheada|pasta|patê|pate|pão|pao|tostas|óleo|oleo|azeite|tapenade|chips",("un",1)),
"Café":("café moído","caf[eé]","cápsula|capsula|solúvel|soluvel|descafeinado|bebida|bolacha|chocolate|iogurte|gelado|creme|licor|leite|frio|latte|cappuccino|mokka|pastilhas|grão|grao|chicória|chicoria|cevada|mistura|monodose|pastelaria|bolo|pastel|pad",("un",1)),
"Chá":("chá","ch[aá]","gelado|ice|bebida|kombucha|bolacha|leite|bolo|chávena|chaleira|bule|frio|limonada|pêssego|pessego|lim[aã]o",("un",1)),
"Canela":("canela em pó","canela","pau|rama|bolacha|bolo|açúcar|acucar|cereais|granola|pastel|iogurte|chá|cha |sobremesa|gelado|creme|maçã|maca|caf[eé]|pão|pao|rolo|tostas|torrada|cobert|mel|arroz|pudim",("un",1)),
"Chocolate negro 85%":("chocolate negro 85","85","",("un",1)),
"Bolachas Maria ou integrais":("bolacha maria","maria|integra","chocolate|recheada|cobert|creme|bebida|leite|cereais|iogurte",("un",2)),
"Pacotes de fruta (pouches)":("saqueta fruta infantil","saqueta|pouch|pur[eé]|fruta","bebida|sumo|iogurte|bolacha|barra|gelatina|néctar|nectar|compota|água|agua",("un",6)),
"Sumos 100% pequenos":("sumo 100% 200ml","sumo|néctar|nectar","1l|1 l|1,5|1.5|litro|garrafa de 1|frasco|concentrado|xarope",("un",6)),
"Queijinhos":("queijinhos","queijinho|porç|porc|vaca que ri|babybel|mini","ralado|fatias|fatiad|bola|cubos",("un",1)),
"Barras de cereais":("barras de cereais","barra","proteína|proteina|chocolate negro|sab[aã]o|chocolate de leite 100g|tablete|gelado",("un",1)),
"Ervilhas":("ervilhas congeladas","ervilha","lata|frasco|conserva|cozid|seca|wasabi|snack|torrada|crocante|proteína|proteina|sopa|creme|pur[eé]|bebida|massa|tortas|vagem|com cenoura|mistura|grão|grao",("kg",1)),
"Espinafres congelados":("espinafres congelados","espinafre","fresco|creme|sopa|pur[eé]|massa|lasanha|empada|pastel|tarte|natas|salada",("un",1)),
"Legumes para sopa":("legumes para sopa congelados","sopa|legumes","creme|pronta|instant|sopa de peixe|sopa de grão|sopa de feij|caldo|tempero|lata|desidrat|pacote|saqueta|wok|salteado|grelhado|assado",("un",2)),
"Brócolos congelados":("brócolos congelados","br[oó]colo","fresco|sopa|creme|pur[eé]|massa|hamb|mistura|com cenoura|salteado|wok",("un",1)),
"Frutos vermelhos":("frutos vermelhos congelados","frutos? (?:vermelho|silvestre|do bosque)|mirtilo|framboesa|amora","iogurte|compota|sumo|néctar|nectar|bebida|chá|cha |gelado|bolacha|barra|tarte|cereais|granola|muesli|desidrat|xarope|doce|chocolate|smoothie|frescos?",("un",1)),
"Edamame":("edamame","edamame","snack|torrado|crocante|massa|hamb|salada|refeição|chips",("un",1)),
"Água":("água mineral 6x1.5l","[aá]gua","gás|gas|com sabor|lim[aã]o|tónica|tonica|coco|micelar|oxigenada|destilada|desmineral|pêssego|pessego|frutos|morango|maçã|maca|perfumada|sanitária|sanitaria|0,33|0,5|33cl|50cl|garrafão|5l|5 l|6l|6 l|1l |1 l$|0,25|0,75|1 litro|vidro",("L",12)),
"Água com gás":("água com gás","g[aá]s","sabor|lim[aã]o|tónica|tonica|isqueiro|cozinha|fogão|botija",("un",1)),
"Sumo de laranja":("sumo de laranja 1l","laranja","néctar|nectar|refrigerante|com gás|gaseificad|200 ?ml|20cl|33cl|0,2|0,25|0,33|mini|pack|xarope|concentrado|bolo|iogurte|gelado|chocolate|compota|doce|refresco",("L",2)),
"Vinho":("vinho tinto","vinho","vinagre|cozinha|bolacha|xarope|sangria|copo|abridor|garrafeira|frisante|espumante|licor|do porto|madeira|moscatel",("un",1)),
"Detergente da loiça":("detergente loiça manual","loi[cç]a","máquina|maquina|pastilha|cápsula|capsula|sal|abrilhantador|tabs|gel|limpa máquina|esfregão|esfregao|esponja|pano|luva|escova|toalh|prato|copo",("un",1)),
"Pastilhas da máquina":("pastilhas máquina loiça","pastilha|cápsula|capsula|tabs","roupa|lavar roupa|wc|sanita|lixívia|lixivia|ar|ambient|limpa máquina|limpa maquina|abrilhantador|sal",("un",1)),
"Detergente da roupa":("detergente roupa líquido","roupa","amaciador|tira.?nódoas|tira.?nodoas|branqueador|cápsula|capsula|pó|po$|toalhetes|cesto|estendal|mola|ferro|tinta|cor caça|spray|perfume|lixívia|lixivia",("un",1)),
"Papel de cozinha":("rolo cozinha","cozinha","higi[eé]nico|guardanapo|alumínio|aluminio|vegetal|película|pelicula|esponja|luva|faca|tesoura|utens|balança|panela|frigideira|pano|toalha de mesa|avental|lixo|pote|forno|sacos|mesa",("un",1)),
"Sacos do lixo":("sacos lixo","lixo|saco","congela|alimentar|compras|aspirador|sandes|cuvete|bolsa|mochila|praia|desporto|roupa|zip|herm[eé]tic|pão|pao|gelo|forno|asar",("un",1)),
"Esponjas":("esponjas cozinha","esponja","banho|maquilhagem|corpo|bebé|bebe|facial|konjac|natural|vegetal|luffa|bolo",("un",1)),
"Multiusos":("multiusos limpeza spray","multiusos|multi.?usos|multi.?superf","toalhetes|panos|pano|esponja|escova|balde|esfregona|vassoura|faca|tesoura|alicate|mola|caixa|saco|cola|fita|óleo|oleo|lubrificante|wd",("un",1)),
"Papel higiénico":("papel higiénico 12 rolos","higi[eé]nico","húmido|humido|toalhitas|cozinha|lenços|lencos|suporte|wc|sanita",("un",1)),
"Pasta de dentes":("pasta de dentes","dent","escova|fio|elixir|colutório|colutorio|infantil|criança|crianca|kids|junior|júnior|bebé|bebe|fixador|prótese|protese|branqueamento|pastilha|chiclete|palito",("un",1)),
"Pasta de dentes infantil":("pasta de dentes criança","dent","escova|fio|elixir|colutório|colutorio|adulto|fixador|prótese|protese|chiclete|palito",("un",1)),
"Gel de banho":("gel de banho","banho","bebé|bebe|infantil|kids|criança|esponja|sais|bomba|espuma de banho|toalha|roupão|roupao|tapete|cortina|brinquedo|óleo|oleo",("un",1)),
"Champô de criança":("champô criança","champ[oô]","adulto|anti.?caspa|homem|men|seco|condicionador|máscara|mascara|amaciador|pet|cão|cao|gato",("un",1)),
"Toalhitas":("toalhitas bebé","toalhit","desmaquilh|óculos|oculos|limpeza|lixívia|lixivia|wc|sanita|íntima|intima|cão|cao|gato|móveis|moveis|chão|chao|vidro|antibacteriana|desinfeta|ecrã|ecra|sapato|roupa",("un",1)),
"Lenços de papel":("lenços de papel","len[cç]o","toalhitas|desmaquilh|óculos|oculos|tecido|pescoço|pescoco|cabeça|cabeca|bolso de tecido|seda|algod|húmido|humido|cozinha|higi[eé]nico|guardanapo",("un",1)),
"Coentros ou salsa":("coentros","coentro|salsa","seca|seco|molho|sementes|pó|po$|desidrat|congelad|frasco|tempero|salsich",("un",1)),
"Morangos ou uvas":("morangos","morango","iogurte|compota|gelado|sumo|néctar|nectar|bebida|leite|bolacha|chocolate|pastilha|gomas|gelatina|xarope|doce|congelad|desidrat|liofiliz|cereais|batido|smoothie|tarte|bolo|aroma|chá|cha |muffin|croissant|natas|kefir|danone|queijo|mousse|pudim|barra|creme|cobertura",("un",1)),
"Tortilhas (wraps)":("wraps tortilhas","tortilha|wrap","chips|frit|batata|ovo|espanhola|nachos|refeição|frango|atum|salmão|salmao|vegetal|sandes|queijo",("un",1)),
"Tostas":("tostas integrais","tosta","mista|queijo|fiambre|refeição|sandes|torradeira|grelhador|sanduicheira|máquina|maquina|pão de forma|pao de forma",("un",1)),
"Camarão congelado":("camarão congelado","camar[aã]o","panado|cocktail|refeição|massa|arroz|caril|tigre cozido|sushi|salada|rissol|pastel|empada|bolinho|sopa|chips|aperitivo|surimi|delícias|delicias|gamba|al ajillo|alho|creme|molho|natas|wok|salteado|paella|lasanha",("un",1)),
"Tempeh ou seitan":("tempeh","tempeh|seitan","",("un",1)),
"Hambúrgueres de tofu ou leguminosas":("hambúrguer vegetal","hamb[uú]rguer","vaca|novilho|frango|peru|porco|carne|atum|salmão|salmao|peixe|pão|pao|molho|queijo",("un",1)),
"Natas":("natas para culinária","natas","bacalhau|gelado|chantilly|batidas|spray|bolo|refeição|sobremesa|massa|batata|frango|salmão|salmao|vegetal|soja|aveia|com cogumelos|cogumelo|molho|empada|tarte",("un",2)),
"Molho de soja":("molho de soja","soja","bebida|tofu|rebentos|feij|lecitina|natas|iogurte|sobremesa|chocolate|nuggets|hamb|proteína|proteina|texturizada|edamame|óleo|oleo|creme|teriyaki|mel|alho|wok",("un",1)),
"Farinha":("farinha trigo","farinha","milho|arroz|aveia|centeio|integral|amêndoa|amendoa|alfarroba|grão|grao|mandioca|tapioca|coco|espelta|sem gl|bolo|panqueca|crepe|fermento|maizena|papa|pão|pao|pizza|tempura|polme|peixe|de rosca",("kg",1)),
"Sal":("sal marinho","sal","sal de|salmão|salmao|salsa|salsich|salada|salgad|salame|salpic|bolacha|batata|amendoim|caju|pistác|pistac|amêndoa|amendoa|manteiga|tremoço|tremoco|caramel|chocolate|pimenta|ervas|sem sal|máquina|maquina|banho|grosso 5|lixívia|lixivia|sais|salva|salteado|salut|sálvia|salvia|salo",("un",1)),
"Especiarias (ver o que falta)":("orégãos","or[eé]g","",("un",1)),
"Pipocas para micro-ondas":("pipocas micro-ondas","pipoca","",("un",1)),
"Gelado":("gelado","gelado","chá|cha |café gelado|cafe gelado|bebida|bolacha|cone|cobertura|forma|máquina|maquina|caixa|termo|copo",("un",1)),
"Mel ou compota":("mel","mel","bolacha|cereais|iogurte|chá|cha |rebuçado|rebucado|bebida|caramel|melão|melao|melancia|melhor|meloa|melba|amêndoa|amendoa|mostarda|molho|frango|barra|granola|leite|creme|carmel|pastilha|gomas|vinagre|presunto|queijo|salmão|salmao|nozes|lim[aã]o e|gengibre e|xarope|tosta|pão|pao",("un",1)),
}
M={"Tofu firme":("kg",1.6),"Tofu fumado":("kg",0.4),"Atum em lata":("kg",0.72),"Sardinhas em lata":("kg",0.5),"Fiambre de peru":("kg",0.4),
"Iogurte grego natural sem açúcar":("kg",1.5),"Ovos":("un",36),"Queijo flamengo fatiado":("kg",0.4),"Queijo fresco":("kg",0.75),"Manteiga":("kg",0.25),
"Mozzarella ralada":("kg",0.2),"Kefir natural":("kg",1.0),"Massa integral":("kg",1.5),"Massinhas para sopa":("kg",0.5),"Grão-de-bico":("kg",1.6),
"Feijão":("kg",1.6),"Polpa de tomate":("kg",1.5),"Sementes de chia ou linhaça":("kg",0.25),"Manteiga de amendoim 100%":("kg",0.35),"Café":("kg",0.25),
"Bolachas Maria ou integrais":("kg",0.4),"Pacotes de fruta (pouches)":("kg",0.6),"Sumos 100% pequenos":("L",1.2),"Cereais do miúdo":("kg",0.375),
"Espinafres congelados":("kg",0.75),"Legumes para sopa":("kg",1.5),"Brócolos congelados":("kg",0.75),"Frutos vermelhos":("kg",0.3),"Edamame":("kg",0.4),
"Cogumelos":("kg",0.5),"Couve-flor":("kg",1),"Camarão congelado":("kg",0.4),"Azeitonas":("kg",0.4),"Chocolate negro 85%":("kg",0.1),"Natas":("L",0.4),
"Bebida de soja sem açúcar":("L",4)}
for k,v in M.items(): S[k]=S[k][:3]+(v,)
for k in ["Maçãs","Laranjas","Peras","Kiwis","Bananas","Limões","Abacates","Batata-doce","Batatas","Cebolas","Alho","Cenouras","Tomate","Pepino","Pimentos","Courgettes","Brócolos","Couve-flor","Abóbora","Cogumelos"]:
    q,inc,exc,m=S[k]; S[k]=(q,"^(?:"+inc+")",exc,m)
q,inc,exc,m=S["Leite meio-gordo"];S["Leite meio-gordo"]=(q,"meio.?gordo",exc,m)
def setq(k,q=None,inc=None,exc=None):
    a,b,c,d=S[k];S[k]=(q or a,inc or b,c if exc is None else exc,d)
setq("Cogumelos","cogumelos brancos")
setq("Massinhas para sopa","massinha")
setq("Chá","chá infusão")
setq("Água","água sem gás",exc="gás|gas |com sabor|lim[aã]o|tónica|tonica|coco|micelar|oxigenada|destilada|desmineral|pêssego|pessego|frutos|morango|perfumada|sanit|0[.,]33|0[.,]5 ?l|33 ?cl|50 ?cl|0[.,]25|0[.,]75|vidro|alcalina|toalhit|atum|néctar|nectar")
setq("Edamame","edamame congelado")
setq("Sumos 100% pequenos","sumo pack 6")
setq("Legumes para sopa","legumes sopa congelados")
def addexc(k,e):
    a,b,c,d=S[k];S[k]=(a,b,(c+"|" if c else "")+e,d)
S["Atum em lata"]=S["Atum em lata"][:3]+(("un",6),); addexc("Atum em lata","385|filete|posta|pack|x ")
S["Sardinhas em lata"]=S["Sardinhas em lata"][:3]+(("un",4),); addexc("Sardinhas em lata","pack|x ")
addexc("Brócolos","bonduelle|iglo"); addexc("Bacalhau demolhado congelado","caldeirada|caras|lascas|migas")
addexc("Alface ou rúcula","sementes"); addexc("Espinafres frescos","sementes|tortellini|em folha continente emb. 750"); addexc("Alho","mo[ií]do|frasco|saqueta")
addexc("Espinafres congelados","pizza|filete|recheado|esparregado|salteado"); addexc("Morangos ou uvas","skyr|nestum|prote")
addexc("Farinha","sarraceno|kibe"); addexc("Lombo de porco","costeleta|bife")
S["Legumes para sopa"]=S["Legumes para sopa"][:3]+(("un",2),)
S["Espinafres congelados"]=S["Espinafres congelados"][:3]+(("un",1),)
a,b,c,d=S["Água"];S["Água"]=(a,b,c.replace("gás|gas |","com g[aá]s|"),d)
S["Bebida de amêndoa"]=("bebida de amêndoa","am[eê]ndoa","chocolate|cacau|baunilha|caf[eé]|barista|proteína|proteina|iogurte|sobremesa|creme|natas|farinha|miolo|laminada|torrada|palitos|pasta|manteiga|bolacha|barra|leite com|coco|arroz|aveia|avel",("L",6))
S["Salsa ou manjericão"]=("salsa fresca","^salsa|manjeric","seca|seco|molho|sementes|pó|po$|desidrat|congelad|frasco|tempero|salsich|pesto",("un",1))
