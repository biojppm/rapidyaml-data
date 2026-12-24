## emit benchmark: dq-prefixrep

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-prefixrep-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-prefixrep-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-prefixrep

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-prefixrep-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-prefixrep-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefixrep: MB/s](./ryml-bm-emit-dq-prefixrep-all-mega_bytes_per_second.png)](./ryml-bm-emit-dq-prefixrep-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-prefixrep: CPU time](./ryml-bm-emit-dq-prefixrep-all-cpu_time_ms.png)](./ryml-bm-emit-dq-prefixrep-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                         emit benchmark: dq-prefixrep                                        |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  704.72 |   9.76x |  875.64% |          1.06 |       0.10x |     -89.75% |
| ryml_yaml_ievt_str               |  739.67 |  10.24x |  924.02% |          1.01 |       0.10x |     -90.23% |
| ryml_yaml_ievt_ostream           |  547.82 |   7.58x |  658.42% |          1.36 |       0.13x |     -86.81% |
| ryml_yaml_ievt_ofstream          |  546.53 |   7.57x |  656.63% |          1.36 |       0.13x |     -86.78% |
| ryml_yaml_ievt_file              |  489.04 |   6.77x |  577.04% |          1.53 |       0.15x |     -85.23% |
| ryml_yaml_ievt_str_file          |  709.63 |   9.82x |  882.44% |          1.05 |       0.10x |     -89.82% |
| ryml_yaml_tree_str_reserve       |  951.29 |  13.17x | 1217.00% |          0.78 |       0.08x |     -92.41% |
| ryml_yaml_tree_str               |  987.44 |  13.67x | 1267.04% |          0.76 |       0.07x |     -92.68% |
| ryml_yaml_tree_ostream           |  570.68 |   7.90x |  690.07% |          1.31 |       0.13x |     -87.34% |
| ryml_yaml_tree_ofstream          |  488.74 |   6.77x |  576.62% |          1.53 |       0.15x |     -85.22% |
| ryml_yaml_tree_file              |  490.38 |   6.79x |  578.89% |          1.52 |       0.15x |     -85.27% |
| ryml_yaml_tree_str_file          |  924.01 |  12.79x | 1179.23% |          0.81 |       0.08x |     -92.18% |
| ryml_yaml_ievt_nosty_str_reserve |  712.56 |   9.86x |  886.50% |          1.05 |       0.10x |     -89.86% |
| ryml_yaml_ievt_nosty_str         |  740.16 |  10.25x |  924.70% |          1.01 |       0.10x |     -90.24% |
| ryml_yaml_ievt_nosty_ostream     |  548.15 |   7.59x |  658.88% |          1.36 |       0.13x |     -86.82% |
| ryml_yaml_ievt_nosty_ofstream    |  547.68 |   7.58x |  658.23% |          1.36 |       0.13x |     -86.81% |
| ryml_yaml_ievt_nosty_file        |  484.50 |   6.71x |  570.76% |          1.54 |       0.15x |     -85.09% |
| ryml_yaml_ievt_nosty_str_file    |  705.06 |   9.76x |  876.11% |          1.06 |       0.10x |     -89.76% |
| ryml_yaml_tree_nosty_str_reserve |  960.74 |  13.30x | 1230.08% |          0.78 |       0.08x |     -92.48% |
| ryml_yaml_tree_nosty_str         |  988.74 |  13.69x | 1268.84% |          0.75 |       0.07x |     -92.69% |
| ryml_yaml_tree_nosty_ostream     |  569.23 |   7.88x |  688.06% |          1.31 |       0.13x |     -87.31% |
| ryml_yaml_tree_nosty_ofstream    |  488.85 |   6.77x |  576.79% |          1.53 |       0.15x |     -85.22% |
| ryml_yaml_tree_nosty_file        |  485.93 |   6.73x |  572.74% |          1.53 |       0.15x |     -85.14% |
| ryml_yaml_tree_nosty_str_file    |  915.54 |  12.68x | 1167.51% |          0.81 |       0.08x |     -92.11% |
| fyaml_str_reserve                |   59.77 |   0.83x |  -17.26% |         12.48 |       1.21x |      20.86% |
| fyaml_str                        |   59.51 |   0.82x |  -17.61% |         12.53 |       1.21x |      21.37% |
| fyaml_ostream                    |   59.27 |   0.82x |  -17.95% |         12.59 |       1.22x |      21.87% |
| yamlcpp_                         |   72.23 |   1.00x |    0.00% |         10.33 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

