## emit benchmark: seq-url

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-seq-url-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-seq-url-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: seq-url

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-seq-url-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-seq-url-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-url: MB/s](./ryml-bm-emit-seq-url-all-mega_bytes_per_second.png)](./ryml-bm-emit-seq-url-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-seq-url: CPU time](./ryml-bm-emit-seq-url-all-cpu_time_ms.png)](./ryml-bm-emit-seq-url-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------+
|                                           emit benchmark: seq-url                                            |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1016.13 | 129.41x | 12841.01% |          0.77 |       0.01x |     -99.23% |
| ryml_yaml_ievt_str               | 1096.83 | 139.69x | 13868.72% |          0.71 |       0.01x |     -99.28% |
| ryml_yaml_ievt_ostream           |  812.49 | 103.48x | 10247.54% |          0.96 |       0.01x |     -99.03% |
| ryml_yaml_ievt_ofstream          |  725.11 |  92.35x |  9134.73% |          1.08 |       0.01x |     -98.92% |
| ryml_yaml_ievt_file              |  752.88 |  95.88x |  9488.43% |          1.04 |       0.01x |     -98.96% |
| ryml_yaml_ievt_str_file          | 1017.40 | 129.57x | 12857.18% |          0.77 |       0.01x |     -99.23% |
| ryml_yaml_tree_str_reserve       | 1113.24 | 141.78x | 14077.79% |          0.70 |       0.01x |     -99.29% |
| ryml_yaml_tree_str               | 1154.59 | 147.04x | 14604.33% |          0.68 |       0.01x |     -99.32% |
| ryml_yaml_tree_ostream           |  778.13 |  99.10x |  9810.00% |          1.00 |       0.01x |     -98.99% |
| ryml_yaml_tree_ofstream          |  731.50 |  93.16x |  9216.10% |          1.07 |       0.01x |     -98.93% |
| ryml_yaml_tree_file              |  780.12 |  99.35x |  9835.29% |          1.00 |       0.01x |     -98.99% |
| ryml_yaml_tree_str_file          | 1049.52 | 133.66x | 13266.26% |          0.74 |       0.01x |     -99.25% |
| ryml_yaml_ievt_nosty_str_reserve | 1016.82 | 129.50x | 12849.77% |          0.77 |       0.01x |     -99.23% |
| ryml_yaml_ievt_nosty_str         |  458.65 |  58.41x |  5741.12% |          1.70 |       0.02x |     -98.29% |
| ryml_yaml_ievt_nosty_ostream     |  385.41 |  49.08x |  4808.42% |          2.02 |       0.02x |     -97.96% |
| ryml_yaml_ievt_nosty_ofstream    |  379.15 |  48.29x |  4728.68% |          2.06 |       0.02x |     -97.93% |
| ryml_yaml_ievt_nosty_file        |  368.52 |  46.93x |  4593.36% |          2.12 |       0.02x |     -97.87% |
| ryml_yaml_ievt_nosty_str_file    |  436.46 |  55.59x |  5458.55% |          1.79 |       0.02x |     -98.20% |
| ryml_yaml_tree_nosty_str_reserve | 1108.79 | 141.21x | 14021.04% |          0.70 |       0.01x |     -99.29% |
| ryml_yaml_tree_nosty_str         |  439.58 |  55.98x |  5498.25% |          1.77 |       0.02x |     -98.21% |
| ryml_yaml_tree_nosty_ostream     |  382.58 |  48.72x |  4772.33% |          2.04 |       0.02x |     -97.95% |
| ryml_yaml_tree_nosty_ofstream    |  370.27 |  47.16x |  4615.66% |          2.11 |       0.02x |     -97.88% |
| ryml_yaml_tree_nosty_file        |  383.45 |  48.83x |  4783.41% |          2.03 |       0.02x |     -97.95% |
| ryml_yaml_tree_nosty_str_file    |  410.69 |  52.30x |  5130.35% |          1.90 |       0.02x |     -98.09% |
| fyaml_str_reserve                |   41.71 |   5.31x |   431.20% |         18.70 |       0.19x |     -81.17% |
| fyaml_str                        |   43.36 |   5.52x |   452.16% |         17.99 |       0.18x |     -81.89% |
| fyaml_ostream                    |   41.44 |   5.28x |   427.80% |         18.82 |       0.19x |     -81.05% |
| yamlcpp_                         |    7.85 |   1.00x |     0.00% |         99.32 |       1.00x |       0.00% |
+----------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

