## Parte 1

# Explicação do código:
Projeto foi desenvolvido em Python utilizando SQLite3, com o objetivo de demonstrar operações básicas de banco de dados, como:
- Criação de tabelas
- Inserção de dados
- Consulta de dados
- Atualização de dados
- Exclusão de dados
- Modificação da estrutura da tabela
- Exclusão de tabelas

# Como executar o projeto:
Certifique-se de ter o Python 3 instalado no seu computador
- Salve o código em um arquivo .py, por exemplo: banco.py
- No terminal, execute o comando: python banco.py
- O script criará o arquivo banco.db (caso não exista) e mostrará no terminal os dados consultados

# Estrutura das tabelas:
- Tabela Livros: 

id	        INTEGER 	PRIMARY KEY
titulo	    TEXT	    Título do livro (único e obrigatório)
autor	    TEXT	    Nome do autor
ano	        INTEGER	    Ano de publicação
genero	    TEXT	    Gênero literário
disponivel	INTEGER	    1 para disponível, 0 para indisponível

- Tabela Usuário:

id	    INTEGER	Chave primária (autoincrementada)
nome	TEXT	Nome do usuário
idade	INTEGER	Idade do usuário

## Parte 2

# Fundamentos de Banco de Dados
- 1: Bancos de dados são fundamentais para a operação eficiente e eficaz das aplicações modernas, pois permitem o gerenciamento de informações de maneira eficaz para tomar decisões, melhorar produtividade e crescimento das empresas. https://www.etice.ce.gov.br/2023/07/25/10-razoes-que-explicam-a-importancia-dos-bancos-de-dados-nos-dias-de-hoje/#:~:text=Bancos%20de%20dados%20são%20fundamentais,produtividade%20e%20impulsionar%20o%20crescimento.

- 2: Banco de Dados Relacional: os dados são organizados em tabelas com linhas e colunas, e a relação entre os dados é estabelecida por meio de chaves primárias e estrangeiras. Banco de Dados NoSQL: são projetados para lidar com dados não estruturados, semiestruturados ou altamente variáveis. Eles podem ser baseados em documentos, em colunas, em gráficos ou em chave-valor.
https://www.alura.com.br/artigos/banco-de-dados?srsltid=AfmBOopwLiaYn2ZxZOsxIYKQ4nCxwCDWasnXbbTR9_sW0mY7gqmDvvrF

- 3: É recomendado usar bancos de dados relacionais em cenários que exigem integridade e consistência rígidas dos dados, como sistemas transacionais financeiros, gerenciamento de estoque ou registros de pacientes, e onde a estrutura dos dados é bem definida e previsível.
https://www.alura.com.br/artigos/sql-nosql-bancos-relacionais-nao-relacionais#:~:text=Quando%20utilizar%20um%20banco%20de%20dados%20relacional?&text=Um%20banco%20de%20dados%20relacional%20é%20adequado%20quando%20os%20dados,relações%20claras%20entre%20as%20entidades.&text=É%20recomendado%20utilizar%20um%20banco,estoque%20ou%20registros%20de%20pacientes.&text=Se%20você%20precisa%20realizar%20consultas,relacional%20é%20uma%20escolha%20adequada.

- 4: Os recursos de hardware afetam a performance de um banco de dados, pois determinam a velocidade e a eficiência com que os dados podem ser processados, acessados e armazenados. Cada componente possui um papel específico e gargalos em qualquer um deles podem limitar o desempenho geral do sistema.
https://pt.linkedin.com/advice/0/what-role-does-hardware-play-database-performance-nsyyf?lang=pt#:~:text=Explore%20como%20o%20hardware%20do%20servidor%20influencia,importância%20de%20componentes%20como%20SSDs%20e%20CPUs.

- 5: Escalabilidade é a capacidade de um sistema gerenciar um volume crescente de trabalho sem comprometer seu desempenho, segurança ou estabilidade. Escalabilidade Vertical consiste em aumentar os recursos de hardware de um único servidor existente, como adicionar mais CPU, memória ou espaço em disco. Escalabilidade Horizontal envolve a adição de mais servidores ao sistema para distribuir a carga de trabalho.
https://aerospike-com.translate.goog/blog/database-scalability/?_x_tr_sl=en&_x_tr_tl=pt&_x_tr_hl=pt&_x_tr_pto=tc

- 6: A organização correta dos dados em bancos relacionais é crucial, pois é a base para garantir a integridade, consistência e eficiência das informações, além de facilitar a manutenção e a escalabilidade do sistema.
www.google.com/url?sa=i&source=web&rct=j&url=https://translate.google.com/translate?u%3Dhttps://www.astera.com/type/blog/relational-database-management-system/%26hl%3Dpt%26sl%3Den%26tl%3Dpt%26client%3Dsge%23:~:text%3DUm%2520banco%2520de%2520dados%2520relacional%2520organiza%2520os%2520dados%2520em%2520tabelas,consultas%2520s%25C3%25A3o%2520realizadas%2520usando%2520SQL.&ved=2ahUKEwiA8-Sk4OeQAxUgpZUCHQEGN2gQqYcPegQIAxAC&opi=89978449&cd&psig=AOvVaw0MOxV6T9bdR57jATddHLJ_&ust=1762869904448000

- 7: Sql é ideal quando o projeto tiver dados estruturados, consistência e integridade de dados (ACID), consultas complexas e relatórios e um volume de dados previsível. NoSql é ideal quando o projeto tiver dados não estruturados ou semi-estruturados, alta escalabilidade horizontal e disponibilidade e desempenho em escala.
https://www.quora.com/What-factors-should-you-consider-when-choosing-between-SQL-and-NoSQL-databases-for-your-project#:~:text=Why%20do%20companies%20use%20both,data%2C%20use%20a%20NoSQL%20database.

# Comandos Sql
- 1: A finalidade do comando SELECT em SQL é recuperar dados de uma ou mais tabelas em um banco de dados. Ele permite consultar informações, especificar quais colunas e linhas retornar, e filtrar, ordenar e agrupar os resultados para extrair dados precisos e relevantes. 
https://www.devmedia.com.br/introducao-ao-comando-select-da-sql/16528

- 2: DML (Data Manipulation Language) e DDL (Data Definition Language) são subconjuntos da linguagem SQL. A DML lida com a manipulação dos dados dentro das tabelas (como inserir, atualizar e excluir), enquanto a DDL é usada para definir a estrutura dos dados (como criar e alterar tabelas e índices).
https://www.dio.me/articles/o-que-sao-as-siglas-ddl-dml-dql-dtl-e-dcl

- 3: A cláusula WHERE em consultas SQL serve para filtrar registros com base em uma condição específica, permitindo que apenas as linhas que atendem a esse critério sejam incluídas no resultado da consulta.
https://www.devmedia.com.br/sql-clausula-where/37645

- 4: O estabelecimento de uma chave primária (PRIMARY KEY) é fundamental em bancos de dados relacionais por várias razões essenciais, principalmente para garantir a integridade dos dados, a unicidade dos registros e permitir a organização e recuperação eficientes das informações. A função primordial de uma chave primária é identificar de forma única cada linha (registro) em uma tabela. Isso significa que não pode haver dois registros na mesma tabela com o mesmo valor de chave primária.
https://www.ibm.com/br-pt/think/topics/primary-key

- 5: O comando UPDATE em SQL é usado para modificar os dados existentes em uma linha de uma tabela. Sua sintaxe básica é UPDATE nome_tabela SET coluna1 = valor1.
https://didatica.tech/tudo-sobre-o-comando-update-em-sql/#:~:text=Sintaxe%20Básica,que%20a%20atualização%20seja%20executada.

- 6: O comando DELETE em SQL remove linhas de uma tabela, mantendo a estrutura da tabela intacta, enquanto o comando DROP exclui a tabela inteira, incluindo todos os seus dados e estrutura.
https://cursos.alura.com.br/forum/topico-diferenca-do-delete-para-o-drop-139817#:~:text=Qual%20seria%20a%20diferença%20entre,mas%20sem%20o%20WHERE)?&text=Olá%20Gabriel%2C%20tudo%20bem?,tabela%20do%20banco%20de%20dados.

- 7: A cláusula ORDER BY organiza os resultados de uma consulta SQL em ordem crescente ou decrescente, com base em uma ou mais colunas especificadas. Ela é utilizada para controlar a ordem da exibição dos dados, o que melhora a legibilidade e a análise. Para ordenar em ordem crescente, basta usar ASC, e para decrescente, usa-se DESC.
https://www.devmedia.com.br/sql-order-by/41225#:~:text=ORDER%20BY%20organiza%20os%20resultados,resultados%20como%20crescente%20ou%20decrescente.&text=SQL:%20Order%20by-,ORDER%20BY%20organiza%20os%20resultados%20de%20acordo%20com%20uma%20ou,(ASC)%2C%20por%20padrão.

- 8: O comando LIMIT em consultas SQL serve para restringir o número de linhas retornadas, limitando o conjunto de resultados a uma quantidade específica de registros.
https://www.devmedia.com.br/sql-limit/41216

# Outros conceitos

- 1: A integração do banco de dados com a camada de backend é fundamental por várias razões, pois é essa conexão que permite que a aplicação seja funcional, dinâmica e segura. É essencial para persistência e gerenciamento de dados, lógica de negócio e processamento, validar informações, processar transações complexas, garantir a integridade dos dados, segurança.
https://www.stackx.com.br/post/banco-de-dados-e-back-end

- 2: Views em bancos de dados são tabelas virtuais que armazenam o resultado de uma consulta SQL pré-definida, sem guardar os dados fisicamente. Elas simplificam consultas complexas, fornecem segurança ao restringir acesso a dados sensíveis e permitem personalizar os dados apresentados para diferentes usuários.
https://medium.com/@flaviagaia/criando-e-utilizando-views-no-sql-simplificando-consultas-e-melhorando-a-produtividade-eae5144f036b#:~:text=O%20que%20são%20Views%20no,mais%20simples%20e%20facilmente%20utilizável.

- 3: As propriedades ACID (Atomicidade, Consistência, Isolamento e Durabilidade) são um conjunto de princípios que garantem a confiabilidade e a integridade dos dados em sistemas de gerenciamento de bancos de dados, especialmente durante o processamento de transações. 
https://www.databricks.com/br/glossary/acid-transactions

- 4: O Princípio do Privilégio Mínimo em segurança de bancos de dados estabelece que um usuário, sistema ou aplicação deve ter apenas o nível mínimo de acesso necessário para realizar suas tarefas ou funções específicas, e nada mais.
www.google.com/url?sa=i&source=web&rct=j&url=https://www.ibm.com/docs/pt-br/aix/7.3.0?topic%3Dprivileges-least-privilege-principle%23:~:text%3DAssim%2520sendo%252C%2520os%2520privil%25C3%25A9gios%2520necess%25C3%25A1rios,proibidas%2520para%2520aplicativos%2520n%25C3%25A3o%2520confi%25C3%25A1veis.&ved=2ahUKEwjdl4P6nOiQAxXxq5UCHRvKC1cQqYcPegQIBhAC&opi=89978449&cd&psig=AOvVaw2D-Z0fMaaV2L7bzm8ld_Ly&ust=1762886189329000
