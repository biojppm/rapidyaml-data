## emit benchmark: scalar_block_folded_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_block_folded_multiline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_block_folded_multiline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_block_folded_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_block_folded_multiline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_block_folded_multiline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_folded_multiline: MB/s](./ryml-bm-emit-scalar_block_folded_multiline-all-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_block_folded_multiline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_folded_multiline: CPU time](./ryml-bm-emit-scalar_block_folded_multiline-all-cpu_time_ms.png)](./ryml-bm-emit-scalar_block_folded_multiline-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                emit benchmark: scalar_block_folded_multiline                                 |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 2418.32 | 299.98x | 29897.53% |          0.03 |       0.00x |     -99.67% |
| ryml_yaml_ievt_str               | 2771.20 | 343.75x | 34274.74% |          0.03 |       0.00x |     -99.71% |
| ryml_yaml_ievt_ostream           | 2313.63 | 286.99x | 28598.85% |          0.03 |       0.00x |     -99.65% |
| ryml_yaml_ievt_ofstream          | 1593.72 | 197.69x | 19668.85% |          0.05 |       0.01x |     -99.49% |
| ryml_yaml_ievt_file              | 1607.45 | 199.39x | 19839.27% |          0.05 |       0.01x |     -99.50% |
| ryml_yaml_ievt_str_file          | 2449.16 | 303.80x | 30279.99% |          0.03 |       0.00x |     -99.67% |
| ryml_yaml_tree_str_reserve       | 2602.47 | 322.82x | 32181.66% |          0.03 |       0.00x |     -99.69% |
| ryml_yaml_tree_str               | 2811.40 | 348.73x | 34773.33% |          0.03 |       0.00x |     -99.71% |
| ryml_yaml_tree_ostream           | 2341.68 | 290.47x | 28946.76% |          0.03 |       0.00x |     -99.66% |
| ryml_yaml_tree_ofstream          | 1587.94 | 196.97x | 19597.25% |          0.05 |       0.01x |     -99.49% |
| ryml_yaml_tree_file              | 1998.25 | 247.87x | 24686.81% |          0.04 |       0.00x |     -99.60% |
| ryml_yaml_tree_str_file          | 2475.88 | 307.11x | 30611.42% |          0.03 |       0.00x |     -99.67% |
| ryml_yaml_ievt_nosty_str_reserve | 2433.31 | 301.83x | 30083.40% |          0.03 |       0.00x |     -99.67% |
| ryml_yaml_ievt_nosty_str         |  712.73 |  88.41x |  8740.91% |          0.10 |       0.01x |     -98.87% |
| ryml_yaml_ievt_nosty_ostream     |  571.12 |  70.84x |  6984.35% |          0.13 |       0.01x |     -98.59% |
| ryml_yaml_ievt_nosty_ofstream    |  540.23 |  67.01x |  6601.19% |          0.13 |       0.01x |     -98.51% |
| ryml_yaml_ievt_nosty_file        |  548.07 |  67.98x |  6698.40% |          0.13 |       0.01x |     -98.53% |
| ryml_yaml_ievt_nosty_str_file    |  686.88 |  85.20x |  8420.18% |          0.11 |       0.01x |     -98.83% |
| ryml_yaml_tree_nosty_str_reserve | 2591.90 | 321.51x | 32050.62% |          0.03 |       0.00x |     -99.69% |
| ryml_yaml_tree_nosty_str         |  619.41 |  76.83x |  7583.35% |          0.12 |       0.01x |     -98.70% |
| ryml_yaml_tree_nosty_ostream     |  645.33 |  80.05x |  7904.79% |          0.11 |       0.01x |     -98.75% |
| ryml_yaml_tree_nosty_ofstream    |  608.11 |  75.43x |  7443.17% |          0.12 |       0.01x |     -98.67% |
| ryml_yaml_tree_nosty_file        |  616.53 |  76.48x |  7547.54% |          0.12 |       0.01x |     -98.69% |
| ryml_yaml_tree_nosty_str_file    |  602.94 |  74.79x |  7379.02% |          0.12 |       0.01x |     -98.66% |
| fyaml_str_reserve                |   52.18 |   6.47x |   547.32% |          1.39 |       0.15x |     -84.55% |
| fyaml_str                        |   52.27 |   6.48x |   548.40% |          1.39 |       0.15x |     -84.58% |
| fyaml_ostream                    |   52.05 |   6.46x |   545.60% |          1.39 |       0.15x |     -84.51% |
| yamlcpp_                         |    8.06 |   1.00x |     0.00% |          9.00 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

