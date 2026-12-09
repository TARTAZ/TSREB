# Strings de busca para Scopus, Web of Science e português (OpenAlex)

Derivadas das 10 consultas (Q1–Q10) já rodadas no OpenAlex, com a mesma lógica booleana, para replicar a Fase I em bases pagas (acesso via biblioteca FGV) e cobrir a literatura em português.

**Como usar:** cole cada string no campo de busca avançada; exporte CSV com título, resumo, ano, tipo, citações, autores, afiliações, palavras-chave e referências. Mesmo recorte do OpenAlex: 1990–2026; artigo, revisão, capítulo e livro.

**Cautelas:** (1) Q9 e Q10 já exigem os dois blocos juntos, então as interseções delas não são achados (ver relatório, seção 4). (2) Sempre confira a contagem antes de exportar. Se passar de ~5.000 registros, restrinja por ano. (3) Scopus e WoS cobrem pouco a literatura em português; use as strings P1–P8 também no OpenAlex, no SciELO e no Google Acadêmico.

## 1. Scopus (campo TITLE-ABS-KEY)

**Q1 dual-use × ecossistema**
```
TITLE-ABS-KEY ( ("dual-use" OR "dual use" OR "civil-military" OR "military-civil" OR "spin-off" OR "spin-in" OR spinoff) AND ("innovation ecosystem" OR "innovation cluster" OR "innovation system" OR "triple helix" OR "quadruple helix" OR "industrial cluster") ) AND PUBYEAR > 1989 AND PUBYEAR < 2027 AND ( DOCTYPE(ar) OR DOCTYPE(re) OR DOCTYPE(ch) OR DOCTYPE(bk) )
```

**Q2 defesa × ecossistema**
```
TITLE-ABS-KEY ( (defense OR defence OR military OR aerospace OR "armed forces") AND ("innovation ecosystem" OR "innovation cluster" OR "innovation system" OR "triple helix" OR "quadruple helix" OR "industrial cluster") ) AND PUBYEAR > 1989 AND PUBYEAR < 2027 AND ( DOCTYPE(ar) OR DOCTYPE(re) OR DOCTYPE(ch) OR DOCTYPE(bk) )
```

**Q3 dual-use × transferência/PI**
```
TITLE-ABS-KEY ( ("dual-use" OR "dual use" OR "civil-military" OR "military-civil" OR "spin-off" OR "spin-in" OR spinoff) AND ("technology transfer" OR "technology transfers" OR commercialization OR "intellectual property") ) AND PUBYEAR > 1989 AND PUBYEAR < 2027 AND ( DOCTYPE(ar) OR DOCTYPE(re) OR DOCTYPE(ch) OR DOCTYPE(bk) )
```

**Q4 orquestração × ecossistema**
```
TITLE-ABS-KEY ( (orchestrator OR orchestration OR "ecosystem orchestration" OR "hub firm" OR keystone) AND ("innovation ecosystem" OR "business ecosystem" OR "entrepreneurial ecosystem" OR "innovation network") ) AND PUBYEAR > 1989 AND PUBYEAR < 2027 AND ( DOCTYPE(ar) OR DOCTYPE(re) OR DOCTYPE(ch) OR DOCTYPE(bk) )
```

**Q5 coerência/proximidade × ecossistema**
```
TITLE-ABS-KEY ( (coherence OR "proximity dimensions" OR "cognitive proximity" OR "institutional proximity") AND (ecosystem OR cluster OR "innovation network") ) AND PUBYEAR > 1989 AND PUBYEAR < 2027 AND ( DOCTYPE(ar) OR DOCTYPE(re) OR DOCTYPE(ch) OR DOCTYPE(bk) )
```

**Q6 Brasil × defesa × inovação**
```
TITLE-ABS-KEY ( (Brazil OR Brazilian) AND (defense OR defence OR military OR aerospace OR "armed forces") AND (innovation OR "technology transfer" OR cluster OR "industrial base") ) AND PUBYEAR > 1989 AND PUBYEAR < 2027 AND ( DOCTYPE(ar) OR DOCTYPE(re) OR DOCTYPE(ch) OR DOCTYPE(bk) )
```

**Q7 base industrial de defesa**
```
TITLE-ABS-KEY ( ("defense industrial base" OR "defence industrial base" OR "defense industry" OR "defence industry") AND (innovation OR "technology transfer" OR "small and medium" OR SME OR supplier) ) AND PUBYEAR > 1989 AND PUBYEAR < 2027 AND ( DOCTYPE(ar) OR DOCTYPE(re) OR DOCTYPE(ch) OR DOCTYPE(bk) )
```

**Q8 fsQCA × ecossistema/capacidades**
```
TITLE-ABS-KEY ( ("fuzzy-set qualitative comparative" OR fsQCA OR "qualitative comparative analysis") AND (ecosystem OR cluster OR "innovation network" OR "technological capabilities" OR "technological capability") ) AND PUBYEAR > 1989 AND PUBYEAR < 2027 AND ( DOCTYPE(ar) OR DOCTYPE(re) OR DOCTYPE(ch) OR DOCTYPE(bk) )
```

**Q9 instituições/PI × defesa**
```
TITLE-ABS-KEY ( ("inclusive institutions" OR "extractive institutions" OR "intellectual property") AND (military OR defense OR defence) AND (innovation OR "technology transfer") ) AND PUBYEAR > 1989 AND PUBYEAR < 2027 AND ( DOCTYPE(ar) OR DOCTYPE(re) OR DOCTYPE(ch) OR DOCTYPE(bk) )
```

**Q10 capacidades tecnológicas × defesa**
```
TITLE-ABS-KEY ( ("technological capabilities" OR "technological capability" OR "technological accumulation" OR "technological learning") AND (defense OR defence OR aerospace OR military) ) AND PUBYEAR > 1989 AND PUBYEAR < 2027 AND ( DOCTYPE(ar) OR DOCTYPE(re) OR DOCTYPE(ch) OR DOCTYPE(bk) )
```

## 2. Web of Science Core Collection (campo TS)

**Q1 dual-use × ecossistema**
```
TS=( ("dual-use" OR "dual use" OR "civil-military" OR "military-civil" OR "spin-off" OR "spin-in" OR spinoff) AND ("innovation ecosystem" OR "innovation cluster" OR "innovation system" OR "triple helix" OR "quadruple helix" OR "industrial cluster") ) AND PY=(1990-2026) AND DT=(Article OR Review OR "Book Chapter" OR Book)
```

**Q2 defesa × ecossistema**
```
TS=( (defense OR defence OR military OR aerospace OR "armed forces") AND ("innovation ecosystem" OR "innovation cluster" OR "innovation system" OR "triple helix" OR "quadruple helix" OR "industrial cluster") ) AND PY=(1990-2026) AND DT=(Article OR Review OR "Book Chapter" OR Book)
```

**Q3 dual-use × transferência/PI**
```
TS=( ("dual-use" OR "dual use" OR "civil-military" OR "military-civil" OR "spin-off" OR "spin-in" OR spinoff) AND ("technology transfer" OR "technology transfers" OR commercialization OR "intellectual property") ) AND PY=(1990-2026) AND DT=(Article OR Review OR "Book Chapter" OR Book)
```

**Q4 orquestração × ecossistema**
```
TS=( (orchestrator OR orchestration OR "ecosystem orchestration" OR "hub firm" OR keystone) AND ("innovation ecosystem" OR "business ecosystem" OR "entrepreneurial ecosystem" OR "innovation network") ) AND PY=(1990-2026) AND DT=(Article OR Review OR "Book Chapter" OR Book)
```

**Q5 coerência/proximidade × ecossistema**
```
TS=( (coherence OR "proximity dimensions" OR "cognitive proximity" OR "institutional proximity") AND (ecosystem OR cluster OR "innovation network") ) AND PY=(1990-2026) AND DT=(Article OR Review OR "Book Chapter" OR Book)
```

**Q6 Brasil × defesa × inovação**
```
TS=( (Brazil OR Brazilian) AND (defense OR defence OR military OR aerospace OR "armed forces") AND (innovation OR "technology transfer" OR cluster OR "industrial base") ) AND PY=(1990-2026) AND DT=(Article OR Review OR "Book Chapter" OR Book)
```

**Q7 base industrial de defesa**
```
TS=( ("defense industrial base" OR "defence industrial base" OR "defense industry" OR "defence industry") AND (innovation OR "technology transfer" OR "small and medium" OR SME OR supplier) ) AND PY=(1990-2026) AND DT=(Article OR Review OR "Book Chapter" OR Book)
```

**Q8 fsQCA × ecossistema/capacidades**
```
TS=( ("fuzzy-set qualitative comparative" OR fsQCA OR "qualitative comparative analysis") AND (ecosystem OR cluster OR "innovation network" OR "technological capabilities" OR "technological capability") ) AND PY=(1990-2026) AND DT=(Article OR Review OR "Book Chapter" OR Book)
```

**Q9 instituições/PI × defesa**
```
TS=( ("inclusive institutions" OR "extractive institutions" OR "intellectual property") AND (military OR defense OR defence) AND (innovation OR "technology transfer") ) AND PY=(1990-2026) AND DT=(Article OR Review OR "Book Chapter" OR Book)
```

**Q10 capacidades tecnológicas × defesa**
```
TS=( ("technological capabilities" OR "technological capability" OR "technological accumulation" OR "technological learning") AND (defense OR defence OR aerospace OR military) ) AND PY=(1990-2026) AND DT=(Article OR Review OR "Book Chapter" OR Book)
```

Observação WoS: o curinga e as aspas funcionam como no Scopus; `AND` dentro do segundo bloco (Q6, Q9) já vem entre parênteses.

## 3. Português (OpenAlex, SciELO, Scopus/WoS com idioma PT)

No OpenAlex, use `title_and_abstract.search:` com a string e o filtro `language:pt`. No Scopus, acrescente `AND LANGUAGE(portuguese)`; na WoS, `AND LA=(Portuguese)`. A cobertura nacional também está em SciELO, BDTD (teses) e Google Acadêmico.

**P1 dual-use × ecossistema**
```
( ("uso dual" OR "duplo uso" OR "dual-use" OR "civil-militar" OR "spin-off" OR "spin-in") AND ("ecossistema de inovação" OR "ecossistemas de inovação" OR "cluster de inovação" OR "arranjo produtivo" OR "tríplice hélice" OR "quádrupla hélice" OR "sistema de inovação" OR "parque tecnológico") )
```

**P2 defesa × ecossistema**
```
( (defesa OR militar OR aeroespacial OR "forças armadas" OR "base industrial de defesa") AND ("ecossistema de inovação" OR "ecossistemas de inovação" OR "cluster" OR "tríplice hélice" OR "sistema de inovação" OR "parque tecnológico" OR "polo tecnológico") )
```

**P3 dual-use × transferência/PI**
```
( ("uso dual" OR "duplo uso" OR "civil-militar" OR "spin-off") AND ("transferência de tecnologia" OR comercialização OR "propriedade intelectual" OR "núcleo de inovação tecnológica" OR NIT) )
```

**P4 orquestração × ecossistema**
```
( (orquestrador OR orquestração OR "empresa âncora" OR "empresa-âncora" OR "governança do ecossistema") AND ("ecossistema de inovação" OR "ecossistema de negócios" OR "ecossistema empreendedor" OR "rede de inovação") )
```

**P5 proximidade × ecossistema**
```
( ("proximidade cognitiva" OR "proximidade institucional" OR "proximidade geográfica" OR coerência) AND (ecossistema OR cluster OR "rede de inovação" OR "arranjo produtivo local") )
```

**P6 defesa × inovação (BR)**
```
( (defesa OR militar OR aeroespacial OR "forças armadas" OR "Exército" OR "Marinha" OR "Aeronáutica") AND (inovação OR "transferência de tecnologia" OR "base industrial" OR "base industrial de defesa") )
```

**P7 fsQCA/QCA**
```
( ("análise qualitativa comparativa" OR fsQCA OR "QCA" OR "conjuntos fuzzy") AND (ecossistema OR cluster OR "capacidades tecnológicas" OR inovação) )
```

**P8 capacidades tecnológicas × defesa**
```
( ("capacidades tecnológicas" OR "capacidade tecnológica" OR "acumulação tecnológica" OR "aprendizado tecnológico") AND (defesa OR aeroespacial OR militar) )
```

## 4. Checklist de execução
- [ ] Rodar Q1–Q10 no Scopus e anotar a contagem de cada uma.
- [ ] Rodar Q1–Q10 na WoS e anotar a contagem.
- [ ] Rodar P1–P8 no OpenAlex (com chave) e no SciELO.
- [ ] Exportar CSV e colocar em `analysis/data/` (arquivos grandes ficam fora do Git).
- [ ] Rodar a análise de novo (`02_analyze.py`) adaptando o carregamento ao formato do Scopus/WoS, e comparar com o OpenAlex (sobreposição por DOI e tendência por ano).
