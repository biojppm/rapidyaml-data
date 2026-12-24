## emit benchmark: compile_commands

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-compile_commands-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-compile_commands-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: compile_commands

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-compile_commands-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-compile_commands-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-compile_commands: MB/s](./ryml-bm-emit-compile_commands-all-mega_bytes_per_second.png)](./ryml-bm-emit-compile_commands-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-compile_commands: CPU time](./ryml-bm-emit-compile_commands-all-cpu_time_ms.png)](./ryml-bm-emit-compile_commands-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                       emit benchmark: compile_commands                                       |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  735.05 | 112.36x | 11136.05% |          0.06 |       0.01x |     -99.11% |
| ryml_yaml_ievt_str               |  749.81 | 114.62x | 11361.70% |          0.06 |       0.01x |     -99.13% |
| ryml_yaml_ievt_ostream           |  612.54 |  93.63x |  9263.41% |          0.08 |       0.01x |     -98.93% |
| ryml_yaml_ievt_ofstream          |  459.98 |  70.31x |  6931.36% |          0.10 |       0.01x |     -98.58% |
| ryml_yaml_ievt_file              |  618.32 |  94.52x |  9351.71% |          0.08 |       0.01x |     -98.94% |
| ryml_yaml_ievt_str_file          |  720.97 | 110.21x | 10920.83% |          0.06 |       0.01x |     -99.09% |
| ryml_yaml_tree_str_reserve       |  658.20 | 100.61x |  9961.37% |          0.07 |       0.01x |     -99.01% |
| ryml_yaml_tree_str               |  668.03 | 102.12x | 10111.62% |          0.07 |       0.01x |     -99.02% |
| ryml_yaml_tree_ostream           |  803.47 | 122.82x | 12181.97% |          0.06 |       0.01x |     -99.19% |
| ryml_yaml_tree_ofstream          |  758.31 | 115.92x | 11491.59% |          0.06 |       0.01x |     -99.14% |
| ryml_yaml_tree_file              |  631.89 |  96.59x |  9559.11% |          0.07 |       0.01x |     -98.96% |
| ryml_yaml_tree_str_file          |  642.39 |  98.20x |  9719.59% |          0.07 |       0.01x |     -98.98% |
| ryml_yaml_ievt_nosty_str_reserve |  748.68 | 114.44x | 11344.41% |          0.06 |       0.01x |     -99.13% |
| ryml_yaml_ievt_nosty_str         |  428.13 |  65.44x |  6444.40% |          0.11 |       0.02x |     -98.47% |
| ryml_yaml_ievt_nosty_ostream     |  406.39 |  62.12x |  6112.14% |          0.12 |       0.02x |     -98.39% |
| ryml_yaml_ievt_nosty_ofstream    |  390.21 |  59.65x |  5864.84% |          0.12 |       0.02x |     -98.32% |
| ryml_yaml_ievt_nosty_file        |  386.03 |  59.01x |  5800.84% |          0.12 |       0.02x |     -98.31% |
| ryml_yaml_ievt_nosty_str_file    |  422.65 |  64.61x |  6360.72% |          0.11 |       0.02x |     -98.45% |
| ryml_yaml_tree_nosty_str_reserve |  657.64 | 100.53x |  9952.77% |          0.07 |       0.01x |     -99.01% |
| ryml_yaml_tree_nosty_str         | 1095.37 | 167.44x | 16643.87% |          0.04 |       0.01x |     -99.40% |
| ryml_yaml_tree_nosty_ostream     |  927.97 | 141.85x | 14085.10% |          0.05 |       0.01x |     -99.30% |
| ryml_yaml_tree_nosty_ofstream    |  851.64 | 130.18x | 12918.27% |          0.05 |       0.01x |     -99.23% |
| ryml_yaml_tree_nosty_file        |  872.13 | 133.31x | 13231.43% |          0.05 |       0.01x |     -99.25% |
| ryml_yaml_tree_nosty_str_file    | 1030.80 | 157.57x | 15656.94% |          0.05 |       0.01x |     -99.37% |
| ryml_json_ievt_str_reserve       |  863.28 | 131.96x | 13096.11% |          0.05 |       0.01x |     -99.24% |
| ryml_json_ievt_str               |  874.51 | 133.68x | 13267.89% |          0.05 |       0.01x |     -99.25% |
| ryml_json_ievt_ostream           |  695.75 | 106.35x | 10535.27% |          0.07 |       0.01x |     -99.06% |
| ryml_json_ievt_ofstream          |  643.23 |  98.32x |  9732.49% |          0.07 |       0.01x |     -98.98% |
| ryml_json_ievt_file              |  969.12 | 148.14x | 14714.00% |          0.05 |       0.01x |     -99.32% |
| ryml_json_ievt_str_file          |  825.51 | 126.19x | 12518.85% |          0.06 |       0.01x |     -99.21% |
| ryml_json_tree_str_reserve       |  907.50 | 138.72x | 13772.06% |          0.05 |       0.01x |     -99.28% |
| ryml_json_tree_str               |  941.38 | 143.90x | 14289.96% |          0.05 |       0.01x |     -99.31% |
| ryml_json_tree_ostream           |  708.82 | 108.35x | 10735.05% |          0.07 |       0.01x |     -99.08% |
| ryml_json_tree_ofstream          |  910.51 | 139.18x | 13818.12% |          0.05 |       0.01x |     -99.28% |
| ryml_json_tree_file              |  710.10 | 108.55x | 10754.59% |          0.07 |       0.01x |     -99.08% |
| ryml_json_tree_str_file          |  889.55 | 135.98x | 13497.79% |          0.05 |       0.01x |     -99.26% |
| ryml_json_ievt_nosty_str_reserve |  857.50 | 131.08x | 13007.86% |          0.05 |       0.01x |     -99.24% |
| ryml_json_ievt_nosty_str         |  486.43 |  74.36x |  7335.66% |          0.10 |       0.01x |     -98.66% |
| ryml_json_ievt_nosty_ostream     |  424.93 |  64.96x |  6395.53% |          0.11 |       0.02x |     -98.46% |
| ryml_json_ievt_nosty_ofstream    |  399.54 |  61.07x |  6007.42% |          0.12 |       0.02x |     -98.36% |
| ryml_json_ievt_nosty_file        |  510.01 |  77.96x |  7696.11% |          0.09 |       0.01x |     -98.72% |
| ryml_json_ievt_nosty_str_file    |  471.06 |  72.01x |  7100.74% |          0.10 |       0.01x |     -98.61% |
| ryml_json_tree_nosty_str_reserve |  906.78 | 138.61x | 13761.12% |          0.05 |       0.01x |     -99.28% |
| ryml_json_tree_nosty_str         |  528.83 |  80.84x |  7983.79% |          0.09 |       0.01x |     -98.76% |
| ryml_json_tree_nosty_ostream     |  474.25 |  72.49x |  7149.47% |          0.10 |       0.01x |     -98.62% |
| ryml_json_tree_nosty_ofstream    |  552.30 |  84.43x |  8342.59% |          0.08 |       0.01x |     -98.82% |
| ryml_json_tree_nosty_file        |  457.66 |  69.96x |  6895.80% |          0.10 |       0.01x |     -98.57% |
| ryml_json_tree_nosty_str_file    |  507.41 |  77.56x |  7656.27% |          0.09 |       0.01x |     -98.71% |
| fyaml_str_reserve                |  417.02 |  63.75x |  6274.63% |          0.11 |       0.02x |     -98.43% |
| fyaml_str                        |  418.51 |  63.97x |  6297.35% |          0.11 |       0.02x |     -98.44% |
| fyaml_ostream                    |  361.22 |  55.22x |  5421.57% |          0.13 |       0.02x |     -98.19% |
| yamlcpp_                         |    6.54 |   1.00x |     0.00% |          7.16 |       1.00x |       0.00% |
| rapidjson_                       |  752.04 | 114.96x | 11395.70% |          0.06 |       0.01x |     -99.13% |
| jsoncpp_                         |  561.40 |  85.82x |  8481.55% |          0.08 |       0.01x |     -98.83% |
| nlohmann_                        |  332.57 |  50.84x |  4983.68% |          0.14 |       0.02x |     -98.03% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

