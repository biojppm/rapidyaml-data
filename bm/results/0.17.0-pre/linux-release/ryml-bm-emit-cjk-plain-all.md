## emit benchmark: cjk-plain

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-cjk-plain-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-cjk-plain-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: cjk-plain

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-cjk-plain-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-cjk-plain-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-plain: MB/s](./ryml-bm-emit-cjk-plain-all-mega_bytes_per_second.png)](./ryml-bm-emit-cjk-plain-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-plain: CPU time](./ryml-bm-emit-cjk-plain-all-cpu_time_ms.png)](./ryml-bm-emit-cjk-plain-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: cjk-plain                                           |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1187.26 | 148.55x | 14754.59% |          0.26 |       0.01x |     -99.33% |
| ryml_yaml_ievt_str               | 1289.80 | 161.37x | 16037.50% |          0.24 |       0.01x |     -99.38% |
| ryml_yaml_ievt_ostream           | 1094.47 | 136.94x | 13593.65% |          0.29 |       0.01x |     -99.27% |
| ryml_yaml_ievt_ofstream          |  957.29 | 119.77x | 11877.29% |          0.33 |       0.01x |     -99.17% |
| ryml_yaml_ievt_file              |  927.17 | 116.00x | 11500.38% |          0.34 |       0.01x |     -99.14% |
| ryml_yaml_ievt_str_file          | 1223.19 | 153.04x | 15204.15% |          0.26 |       0.01x |     -99.35% |
| ryml_yaml_tree_str_reserve       | 1450.18 | 181.44x | 18044.18% |          0.22 |       0.01x |     -99.45% |
| ryml_yaml_tree_str               | 1587.18 | 198.58x | 19758.19% |          0.20 |       0.01x |     -99.50% |
| ryml_yaml_tree_ostream           | 1154.95 | 144.50x | 14350.29% |          0.27 |       0.01x |     -99.31% |
| ryml_yaml_tree_ofstream          |  974.13 | 121.88x | 12087.96% |          0.32 |       0.01x |     -99.18% |
| ryml_yaml_tree_file              |  976.38 | 122.16x | 12116.17% |          0.32 |       0.01x |     -99.18% |
| ryml_yaml_tree_str_file          | 1460.92 | 182.79x | 18178.55% |          0.21 |       0.01x |     -99.45% |
| ryml_yaml_ievt_nosty_str_reserve | 1194.02 | 149.39x | 14839.21% |          0.26 |       0.01x |     -99.33% |
| ryml_yaml_ievt_nosty_str         |  748.33 |  93.63x |  9262.79% |          0.42 |       0.01x |     -98.93% |
| ryml_yaml_ievt_nosty_ostream     |  635.35 |  79.49x |  7849.21% |          0.49 |       0.01x |     -98.74% |
| ryml_yaml_ievt_nosty_ofstream    |  618.19 |  77.35x |  7634.63% |          0.51 |       0.01x |     -98.71% |
| ryml_yaml_ievt_nosty_file        |  592.16 |  74.09x |  7308.93% |          0.53 |       0.01x |     -98.65% |
| ryml_yaml_ievt_nosty_str_file    |  720.82 |  90.19x |  8918.67% |          0.43 |       0.01x |     -98.89% |
| ryml_yaml_tree_nosty_str_reserve | 1504.47 | 188.23x | 18723.40% |          0.21 |       0.01x |     -99.47% |
| ryml_yaml_tree_nosty_str         |  832.17 | 104.12x | 10311.78% |          0.38 |       0.01x |     -99.04% |
| ryml_yaml_tree_nosty_ostream     |  696.39 |  87.13x |  8612.97% |          0.45 |       0.01x |     -98.85% |
| ryml_yaml_tree_nosty_ofstream    |  647.87 |  81.06x |  8005.93% |          0.48 |       0.01x |     -98.77% |
| ryml_yaml_tree_nosty_file        |  652.25 |  81.61x |  8060.75% |          0.48 |       0.01x |     -98.77% |
| ryml_yaml_tree_nosty_str_file    |  802.81 | 100.44x |  9944.45% |          0.39 |       0.01x |     -99.00% |
| fyaml_str_reserve                |   62.07 |   7.77x |   676.64% |          5.04 |       0.13x |     -87.12% |
| fyaml_str                        |   62.03 |   7.76x |   676.09% |          5.05 |       0.13x |     -87.11% |
| fyaml_ostream                    |   60.96 |   7.63x |   662.65% |          5.14 |       0.13x |     -86.89% |
| yamlcpp_                         |    7.99 |   1.00x |     0.00% |         39.17 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

