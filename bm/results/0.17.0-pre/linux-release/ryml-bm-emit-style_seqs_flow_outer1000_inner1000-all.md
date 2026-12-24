## emit benchmark: style_seqs_flow_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner1000-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner1000-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner1000: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-all-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner1000: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-all-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                             emit benchmark: style_seqs_flow_outer1000_inner1000                             |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  353.17 |  81.13x | 8012.53% |         11.03 |       0.01x |     -98.77% |
| ryml_yaml_ievt_str               |  361.89 |  83.13x | 8212.86% |         10.76 |       0.01x |     -98.80% |
| ryml_yaml_ievt_ostream           |  206.62 |  47.46x | 4646.07% |         18.85 |       0.02x |     -97.89% |
| ryml_yaml_ievt_ofstream          |  182.78 |  41.99x | 4098.59% |         21.30 |       0.02x |     -97.62% |
| ryml_yaml_ievt_file              |  182.58 |  41.94x | 4093.83% |         21.33 |       0.02x |     -97.62% |
| ryml_yaml_ievt_str_file          |  351.68 |  80.78x | 7978.27% |         11.07 |       0.01x |     -98.76% |
| ryml_yaml_tree_str_reserve       |  276.08 |  63.42x | 6241.74% |         14.10 |       0.02x |     -98.42% |
| ryml_yaml_tree_str               |  270.51 |  62.14x | 6113.81% |         14.39 |       0.02x |     -98.39% |
| ryml_yaml_tree_ostream           |  174.32 |  40.04x | 3904.15% |         22.34 |       0.02x |     -97.50% |
| ryml_yaml_tree_ofstream          |  155.18 |  35.65x | 3464.53% |         25.09 |       0.03x |     -97.19% |
| ryml_yaml_tree_file              |  155.38 |  35.69x | 3469.09% |         25.06 |       0.03x |     -97.20% |
| ryml_yaml_tree_str_file          |  262.41 |  60.28x | 5927.60% |         14.84 |       0.02x |     -98.34% |
| ryml_yaml_ievt_nosty_str_reserve |  353.19 |  81.13x | 8012.86% |         11.03 |       0.01x |     -98.77% |
| ryml_yaml_ievt_nosty_str         |  224.67 |  51.61x | 5060.76% |         17.33 |       0.02x |     -98.06% |
| ryml_yaml_ievt_nosty_ostream     |  162.75 |  37.38x | 3638.48% |         23.93 |       0.03x |     -97.33% |
| ryml_yaml_ievt_nosty_ofstream    |  138.23 |  31.75x | 3075.16% |         28.17 |       0.03x |     -96.85% |
| ryml_yaml_ievt_nosty_file        |  137.08 |  31.49x | 3048.88% |         28.41 |       0.03x |     -96.82% |
| ryml_yaml_ievt_nosty_str_file    |  221.32 |  50.84x | 4983.90% |         17.59 |       0.02x |     -98.03% |
| ryml_yaml_tree_nosty_str_reserve |  273.38 |  62.80x | 6179.61% |         14.24 |       0.02x |     -98.41% |
| ryml_yaml_tree_nosty_str         |  155.43 |  35.70x | 3470.19% |         25.05 |       0.03x |     -97.20% |
| ryml_yaml_tree_nosty_ostream     |   89.90 |  20.65x | 1965.15% |         43.31 |       0.05x |     -95.16% |
| ryml_yaml_tree_nosty_ofstream    |   82.19 |  18.88x | 1787.95% |         47.38 |       0.05x |     -94.70% |
| ryml_yaml_tree_nosty_file        |   95.80 |  22.01x | 2100.59% |         40.65 |       0.05x |     -95.46% |
| ryml_yaml_tree_nosty_str_file    |  149.94 |  34.44x | 3344.14% |         25.97 |       0.03x |     -97.10% |
| fyaml_str_reserve                |   21.33 |   4.90x |  390.02% |        182.54 |       0.20x |     -79.59% |
| fyaml_str                        |   21.44 |   4.92x |  392.45% |        181.64 |       0.20x |     -79.69% |
| fyaml_ostream                    |   19.17 |   4.40x |  340.32% |        203.14 |       0.23x |     -77.29% |
| yamlcpp_                         |    4.35 |   1.00x |    0.00% |        894.47 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

