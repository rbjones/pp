# DTD Contents

The table follows the serial HOL code-compilation order and dependencies in `hol.mkf`. The final column names the source compiled immediately before each DTD, which establishes its HOL context. Independent prerequisites may run in a different order with parallel make.

Only DTDs compiled into the HOL database are listed in the table.

| Order | DTD | Title | Immediately preceding source (HOL context) |
| ---: | --- | --- | --- |
| 1 | [dtd108](dtd108.pp) | Porting Strategy and Portability Infrastructure Detailed Design | HOL bootstrap (no preceding source) |
| 2 | [dtd002](dtd002.pp) | Detailed Design of System Control and Basic Error Reporting | [imp108](imp108.pp) |
| 3 | [dtd001](dtd001.pp) | Detailed Design for Standard ML Utilities | [imp002](imp002.pp) |
| 4 | [dtd122](dtd122.pp) | Unicode and UTF-8: Detailed Design | [imp001](imp001.pp) |
| 5 | [dtd110](dtd110.pp) | File and Terminal Reader Writer | [imp122](imp122.pp) |
| 6 | [dtd003](dtd003.pp) | Detailed Design for Types and Terms | [imp110](imp110.pp) |
| 7 | [dtd006](dtd006.pp) | Detailed Design for the Abstract Data Type $THM$ | [imp003](imp003.pp) |
| 8 | [dtd004](dtd004.pp) | Detailed Design for Derived Terms | [imp006](imp006.pp) |
| 9 | [dtd010](dtd010.pp) | Detailed Design for Warning Message Subsystem | [imp004](imp004.pp) |
| 10 | [dtd012](dtd012.pp) | Detailed Design for the Interface to the Abstract Data Type $THM$ | [imp010](imp010.pp) |
| 11 | [dtd015](dtd015.pp) | HOL PDS Lexical Analyser Detailed Design | [imp012](imp012.pp) |
| 12 | [dtd011](dtd011.pp) | Detailed Design of Antiunification | [imp015](imp015.pp) |
| 13 | [dtd020](dtd020.pp) | Detailed Design for ICL HOL Symbol Table | [imp011](imp011.pp) |
| 14 | [dtd019](dtd019.pp) | Detailed Design for ICL HOL Parser | [imp020](imp020.pp) |
| 15 | [dtd014](dtd014.pp) | Detailed Design for Unification | [imp019](imp019.pp) |
| 16 | [dtd016](dtd016.pp) | Detailed Design for Type Inference | [imp014](imp014.pp) |
| 17 | [dtd022](dtd022.pp) | Detailed Design for Parser Interface | [imp016](imp016.pp) |
| 18 | [dtd023](dtd023.pp) | Detailed Design for Basic Definitions and Axioms | [imp022](imp022.pp) |
| 19 | [dtd024](dtd024.pp) | Detailed Design of `Oppen' Formatting Routines | [dtd023](dtd023.pp) |
| 20 | [dtd031](dtd031.pp) | Detailed Design of Pretty Printer Support Structure | [imp024](imp024.pp) |
| 21 | [dtd032](dtd032.pp) | Detailed Design of the HOL Pretty Printer | [imp031](imp031.pp) |
| 22 | [dtd025](dtd025.pp) | Detailed Design of Pretty Printer | [imp032](imp032.pp) |
| 23 | [dtd120](dtd120.pp) | Higher-Order Matching: Detailed Design | [imp023](imp023.pp) |
| 24 | [dtd007](dtd007.pp) | Detailed Design for the Derived Rules of Inference | [imp120](imp120.pp) |
| 25 | [dtd008](dtd008.pp) | Detailed Design for Discrimination Nets | [imp007](imp007.pp) |
| 26 | [dtd009](dtd009.pp) | Detailed Design for Tactics I | [imp008](imp008.pp) |
| 27 | [dtd051](dtd051.pp) | Proof Contexts | [imp009](imp009.pp) |
| 28 | [dtd028](dtd028.pp) | Detailed Design for Tactics II | [imp051](imp051.pp) |
| 29 | [dtd026](dtd026.pp) | Detailed Design of Rewriting Rules and Tactics | [imp028](imp028.pp) |
| 30 | [dtd030](dtd030.pp) | Detailed Design for the Subgoal Package | [imp026](imp026.pp) |
| 31 | [dtd033](dtd033.pp) | Detailed Design for Theory Lister | [imp030](imp030.pp) |
| 32 | [dtd121](dtd121.pp) | Theorem Finder: Detailed Design | [imp033](imp033.pp) |
| 33 | [dtd037](dtd037.pp) | Detailed Design for the Theory of Pairs | [imp121](imp121.pp) |
| 34 | [dtd038](dtd038.pp) | Elementary Theory of Arithmetic | [imp037](imp037.pp) |
| 35 | [dtd039](dtd039.pp) | Detailed Design for the Theory of Lists | [imp038](imp038.pp) |
| 36 | [dtd040](dtd040.pp) | Detailed Design for the Theory of Characters and Strings | [imp039](imp039.pp) |
| 37 | [dtd103](dtd103.pp) | Detailed Design for Conjecture Database | [imp040](imp040.pp) |
| 38 | [dtd045](dtd045.pp) | Detailed Design for the General Purpose Theories | [imp103](imp103.pp) |
| 39 | [dtd027](dtd027.pp) | Detailed Design of Derived Rules of Inference II | [imp045](imp045.pp) |
| 40 | [dtd029](dtd029.pp) | Detailed Design of Tactics III | [imp027](imp027.pp) |
| 41 | [dtd044](dtd044.pp) | Detailed Design for the Theory of Sets | [imp029](imp029.pp) |
| 42 | [dtd046](dtd046.pp) | Detailed Design of Constant Specification Tools | [imp044](imp044.pp) |
| 43 | [dtd058](dtd058.pp) | Detailed Design of Automatic Existence Proofs | [imp046](imp046.pp) |
| 44 | [dtd059](dtd059.pp) | Detailed Design of Product Types | [imp058](imp058.pp) |
| 45 | [dtd057](dtd057.pp) | Detailed Design of Computational Conversions | [imp059](imp059.pp) |
| 46 | [dtd067](dtd067.pp) | Detailed Design of the Resolution Facilities | [imp057](imp057.pp) |
| 47 | [dtd076](dtd076.pp) | Detailed Design of the Proof Contexts I | [imp067](imp067.pp) |
| 48 | [dtd081](dtd081.pp) | Detailed Design of Algebraic Normalisation Conversions | [imp076](imp076.pp) |
| 49 | [dtd082](dtd082.pp) | Detailed Design of Linear Arithmetic Proof Procedure | [imp081](imp081.pp) |
| 50 | [dtd084](dtd084.pp) | Detailed Design of Propositional Calculus with Equality Proof Procedures | [imp082](imp082.pp) |
| 51 | [dtd071](dtd071.pp) | Detailed Design for the Theory of Relations | [imp084](imp084.pp) |
| 52 | [dtd072](dtd072.pp) | Detailed Design for the Theory of Functional Relations | [imp071](imp071.pp) |
| 53 | [dtd074](dtd074.pp) | Detailed Design for the Theory of Sequences | [imp072](imp072.pp) |
| 54 | [dtd073](dtd073.pp) | Detailed Design for the Theory of Finite Sets | [imp074](imp074.pp) |
| 55 | [dtd093](dtd093.pp) | Theory of Integers | [imp073](imp073.pp) |
| 56 | [dtd036](dtd036.pp) | HOL PDS System Initialisation | [imp093](imp093.pp) |
| 57 | [dtd105](dtd105.pp) | Detailed Design of Integer Arithmetic Proof Procedure | [imp036](imp036.pp) |
| 58 | [dtd092](dtd092.pp) | Zorn's Lemma and Cardinality | [imp105](imp105.pp) |
| 59 | [dtd114](dtd114.pp) | Detailed Design: Theory of Dyadic Rationals | [imp092](imp092.pp) |
| 60 | [dtd115](dtd115.pp) | Detailed Design: Theory of Orderings | [imp114](imp114.pp) |
| 61 | [dtd119](dtd119.pp) | Quantifier Elimination Toolkit: Detailed Design | [imp115](imp115.pp) |
| 62 | [dtd116](dtd116.pp) | Detailed Design: Theory of Real Numbers | [imp119](imp119.pp) |

## Not compiled into the HOL database

These DTDs are not part of the HOL database compilation sequence above.

| DTD | Title |
| --- | --- |
| [dtd013](dtd013.pp) | Detailed Design of the Module Test Harness |
| [dtd017](dtd017.pp) | SLRP Parser Generator |
| [dtd018](dtd018.pp) | Detailed Design for SLRP Parser Driver |
| [dtd035](dtd035.pp) | Detailed Design for Theory Design Support Tools |
| [dtd099](dtd099.pp) | Detailed Design of the UNIX Interface for ProofPower under Solaris 2 |
| [dtd100](dtd100.pp) | Design of Document Handling Commands |
| [dtd106](dtd106.pp) | Detailed Design of Arithmetic Proof Procedures For Z |
