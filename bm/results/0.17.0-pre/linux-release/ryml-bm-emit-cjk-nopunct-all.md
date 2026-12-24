## emit benchmark: cjk-nopunct

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-cjk-nopunct-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-cjk-nopunct-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: cjk-nopunct

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-cjk-nopunct-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-cjk-nopunct-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-nopunct: MB/s](./ryml-bm-emit-cjk-nopunct-all-mega_bytes_per_second.png)](./ryml-bm-emit-cjk-nopunct-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-nopunct: CPU time](./ryml-bm-emit-cjk-nopunct-all-cpu_time_ms.png)](./ryml-bm-emit-cjk-nopunct-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                         emit benchmark: cjk-nopunct                                          |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1196.89 | 150.27x | 14927.10% |          0.27 |       0.01x |     -99.33% |
| ryml_yaml_ievt_str               | 1298.19 | 162.99x | 16198.85% |          0.24 |       0.01x |     -99.39% |
| ryml_yaml_ievt_ostream           | 1109.87 | 139.34x | 13834.48% |          0.29 |       0.01x |     -99.28% |
| ryml_yaml_ievt_ofstream          |  962.80 | 120.88x | 11988.07% |          0.33 |       0.01x |     -99.17% |
| ryml_yaml_ievt_file              |  936.27 | 117.55x | 11654.97% |          0.34 |       0.01x |     -99.15% |
| ryml_yaml_ievt_str_file          | 1227.11 | 154.07x | 15306.52% |          0.26 |       0.01x |     -99.35% |
| ryml_yaml_tree_str_reserve       | 1515.52 | 190.27x | 18927.43% |          0.21 |       0.01x |     -99.47% |
| ryml_yaml_tree_str               | 1590.52 | 199.69x | 19869.11% |          0.20 |       0.01x |     -99.50% |
| ryml_yaml_tree_ostream           | 1166.44 | 146.45x | 14544.71% |          0.27 |       0.01x |     -99.32% |
| ryml_yaml_tree_ofstream          | 1014.09 | 127.32x | 12632.02% |          0.31 |       0.01x |     -99.21% |
| ryml_yaml_tree_file              | 1086.03 | 136.35x | 13535.23% |          0.29 |       0.01x |     -99.27% |
| ryml_yaml_tree_str_file          | 1461.65 | 183.51x | 18251.21% |          0.22 |       0.01x |     -99.46% |
| ryml_yaml_ievt_nosty_str_reserve | 1192.09 | 149.67x | 14866.82% |          0.27 |       0.01x |     -99.33% |
| ryml_yaml_ievt_nosty_str         |  749.65 |  94.12x |  9311.97% |          0.42 |       0.01x |     -98.94% |
| ryml_yaml_ievt_nosty_ostream     |  675.83 |  84.85x |  8385.04% |          0.47 |       0.01x |     -98.82% |
| ryml_yaml_ievt_nosty_ofstream    |  624.56 |  78.41x |  7741.35% |          0.51 |       0.01x |     -98.72% |
| ryml_yaml_ievt_nosty_file        |  597.57 |  75.02x |  7402.49% |          0.53 |       0.01x |     -98.67% |
| ryml_yaml_ievt_nosty_str_file    |  728.86 |  91.51x |  9050.87% |          0.44 |       0.01x |     -98.91% |
| ryml_yaml_tree_nosty_str_reserve | 1494.88 | 187.68x | 18668.29% |          0.21 |       0.01x |     -99.47% |
| ryml_yaml_tree_nosty_str         |  837.09 | 105.10x | 10409.80% |          0.38 |       0.01x |     -99.05% |
| ryml_yaml_tree_nosty_ostream     |  696.96 |  87.50x |  8650.39% |          0.46 |       0.01x |     -98.86% |
| ryml_yaml_tree_nosty_ofstream    |  641.38 |  80.53x |  7952.59% |          0.49 |       0.01x |     -98.76% |
| ryml_yaml_tree_nosty_file        |  651.18 |  81.76x |  8075.57% |          0.49 |       0.01x |     -98.78% |
| ryml_yaml_tree_nosty_str_file    |  798.20 | 100.21x |  9921.41% |          0.40 |       0.01x |     -99.00% |
| fyaml_str_reserve                |   61.51 |   7.72x |   672.24% |          5.16 |       0.13x |     -87.05% |
| fyaml_str                        |   61.84 |   7.76x |   676.46% |          5.13 |       0.13x |     -87.12% |
| fyaml_ostream                    |   60.99 |   7.66x |   665.75% |          5.20 |       0.13x |     -86.94% |
| yamlcpp_                         |    7.96 |   1.00x |     0.00% |         39.83 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

