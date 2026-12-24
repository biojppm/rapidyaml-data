## emit benchmark: block

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-block-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-block-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: block

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-block-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-block-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-block: MB/s](./ryml-bm-emit-block-all-mega_bytes_per_second.png)](./ryml-bm-emit-block-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-block: CPU time](./ryml-bm-emit-block-all-cpu_time_ms.png)](./ryml-bm-emit-block-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                            emit benchmark: block                                             |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1270.28 |  92.90x |  9190.10% |         64.30 |       0.01x |     -98.92% |
| ryml_yaml_ievt_str               | 1407.09 | 102.91x | 10190.64% |         58.05 |       0.01x |     -99.03% |
| ryml_yaml_ievt_ostream           |  261.97 |  19.16x |  1815.87% |        311.81 |       0.05x |     -94.78% |
| ryml_yaml_ievt_ofstream          |  262.77 |  19.22x |  1821.73% |        310.86 |       0.05x |     -94.80% |
| ryml_yaml_ievt_file              |  394.49 |  28.85x |  2785.07% |        207.06 |       0.03x |     -96.53% |
| ryml_yaml_ievt_str_file          | 1143.06 |  83.60x |  8259.67% |         71.46 |       0.01x |     -98.80% |
| ryml_yaml_tree_str_reserve       | 1076.66 |  78.74x |  7774.12% |         75.87 |       0.01x |     -98.73% |
| ryml_yaml_tree_str               | 1002.50 |  73.32x |  7231.75% |         81.48 |       0.01x |     -98.64% |
| ryml_yaml_tree_ostream           |  261.53 |  19.13x |  1812.69% |        312.32 |       0.05x |     -94.77% |
| ryml_yaml_tree_ofstream          |  255.97 |  18.72x |  1771.99% |        319.12 |       0.05x |     -94.66% |
| ryml_yaml_tree_file              |  403.91 |  29.54x |  2853.95% |        202.23 |       0.03x |     -96.61% |
| ryml_yaml_tree_str_file          |  853.61 |  62.43x |  6142.79% |         95.69 |       0.02x |     -98.40% |
| ryml_yaml_ievt_nosty_str_reserve | 1286.22 |  94.07x |  9306.72% |         63.51 |       0.01x |     -98.94% |
| ryml_yaml_ievt_nosty_str         |  793.01 |  58.00x |  5699.65% |        103.00 |       0.02x |     -98.28% |
| ryml_yaml_ievt_nosty_ostream     |  230.54 |  16.86x |  1586.00% |        354.32 |       0.06x |     -94.07% |
| ryml_yaml_ievt_nosty_ofstream    |  231.97 |  16.96x |  1596.46% |        352.13 |       0.06x |     -94.11% |
| ryml_yaml_ievt_nosty_file        |  321.84 |  23.54x |  2253.74% |        253.80 |       0.04x |     -95.75% |
| ryml_yaml_ievt_nosty_str_file    |  704.39 |  51.51x |  5051.48% |        115.96 |       0.02x |     -98.06% |
| ryml_yaml_tree_nosty_str_reserve | 1078.48 |  78.87x |  7787.37% |         75.74 |       0.01x |     -98.73% |
| ryml_yaml_tree_nosty_str         |  627.71 |  45.91x |  4490.71% |        130.13 |       0.02x |     -97.82% |
| ryml_yaml_tree_nosty_ostream     |  230.50 |  16.86x |  1585.72% |        354.38 |       0.06x |     -94.07% |
| ryml_yaml_tree_nosty_ofstream    |  233.70 |  17.09x |  1609.13% |        349.52 |       0.06x |     -94.15% |
| ryml_yaml_tree_nosty_file        |  330.00 |  24.13x |  2313.45% |        247.52 |       0.04x |     -95.86% |
| ryml_yaml_tree_nosty_str_file    |  545.87 |  39.92x |  3892.20% |        149.64 |       0.03x |     -97.50% |
| fyaml_str_reserve                |   33.36 |   2.44x |   144.00% |       2448.29 |       0.41x |     -59.02% |
| fyaml_str                        |   33.44 |   2.45x |   144.53% |       2443.00 |       0.41x |     -59.10% |
| fyaml_ostream                    |   31.67 |   2.32x |   131.60% |       2579.33 |       0.43x |     -56.82% |
| yamlcpp_                         |   13.67 |   1.00x |     0.00% |       5973.81 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

