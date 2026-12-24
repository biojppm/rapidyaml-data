## parse benchmark: flow

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-flow-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-flow-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: flow

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-flow-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-flow-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-flow: MB/s](./ryml-bm-parse-flow-all-mega_bytes_per_second.png)](./ryml-bm-parse-flow-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-flow: CPU time](./ryml-bm-parse-flow-all-cpu_time_ms.png)](./ryml-bm-parse-flow-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                    parse benchmark: flow                                                    |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  256.43 |  45.33x | 4432.68% |        135.10 |       0.02x |     -97.79% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  142.25 |  25.14x | 2414.39% |        243.54 |       0.04x |     -96.02% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  255.66 |  45.19x | 4418.93% |        135.51 |       0.02x |     -97.79% |
| ryml_yaml_ievt_resize_inplace_reuse              |  252.50 |  44.63x | 4363.11% |        137.20 |       0.02x |     -97.76% |
| ryml_yaml_ievt_resize_inplace_reserve            |  255.15 |  45.10x | 4409.96% |        135.78 |       0.02x |     -97.78% |
| ryml_yaml_ievt_resize_inplace                    |  142.60 |  25.21x | 2420.51% |        242.95 |       0.04x |     -96.03% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  300.56 |  53.13x | 5212.57% |        115.27 |       0.02x |     -98.12% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  113.11 |  19.99x | 1899.32% |        306.28 |       0.05x |     -95.00% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  300.37 |  53.09x | 5209.23% |        115.34 |       0.02x |     -98.12% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  301.14 |  53.23x | 5222.92% |        115.04 |       0.02x |     -98.12% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  299.34 |  52.91x | 5191.07% |        115.73 |       0.02x |     -98.11% |
| ryml_yaml_ievt_noresize_inplace                  |  149.63 |  26.45x | 2544.84% |        231.53 |       0.04x |     -96.22% |
| ryml_yaml_tree_inplace_nofilter_reserve          |   63.22 |  11.18x | 1017.52% |        547.96 |       0.09x |     -91.05% |
| ryml_yaml_tree_inplace_nofilter                  |  185.97 |  32.87x | 3187.20% |        186.28 |       0.03x |     -96.96% |
| ryml_yaml_tree_inplace_reuse_reserve             |  212.80 |  37.61x | 3661.32% |        162.80 |       0.03x |     -97.34% |
| ryml_yaml_tree_inplace_reuse                     |  212.83 |  37.62x | 3661.96% |        162.78 |       0.03x |     -97.34% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  212.48 |  37.56x | 3655.66% |        163.05 |       0.03x |     -97.34% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  214.50 |  37.91x | 3691.44% |        161.51 |       0.03x |     -97.36% |
| ryml_yaml_tree_inplace_reserve                   |   61.69 |  10.90x |  990.39% |        561.59 |       0.09x |     -90.83% |
| ryml_yaml_tree_inplace                           |  138.22 |  24.43x | 2343.20% |        250.64 |       0.04x |     -95.91% |
| ryml_yaml_tree_arena_nofilter_reserve            |   59.53 |  10.52x |  952.32% |        581.91 |       0.10x |     -90.50% |
| ryml_yaml_tree_arena_nofilter                    |  133.44 |  23.59x | 2258.74% |        259.61 |       0.04x |     -95.76% |
| ryml_yaml_tree_arena_reuse_reserve               |  209.12 |  36.96x | 3596.42% |        165.66 |       0.03x |     -97.29% |
| ryml_yaml_tree_arena_reuse                       |  209.53 |  37.04x | 3603.68% |        165.34 |       0.03x |     -97.30% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  209.20 |  36.98x | 3597.78% |        165.60 |       0.03x |     -97.30% |
| ryml_yaml_tree_arena_reuse_nofilter              |  127.78 |  22.59x | 2158.63% |        271.12 |       0.04x |     -95.57% |
| ryml_yaml_tree_arena_reserve                     |   59.81 |  10.57x |  957.24% |        579.20 |       0.09x |     -90.54% |
| ryml_yaml_tree_arena                             |  129.34 |  22.86x | 2186.26% |        267.84 |       0.04x |     -95.63% |
| libyaml_arena                                    |   36.81 |   6.51x |  550.59% |        941.23 |       0.15x |     -84.63% |
| libyaml_arena_reuse                              |   35.31 |   6.24x |  524.06% |        981.25 |       0.16x |     -83.98% |
| libfyaml_arena                                   |   27.78 |   4.91x |  391.07% |       1246.99 |       0.20x |     -79.64% |
| yamlcpp_arena                                    |    5.66 |   1.00x |    0.00% |       6123.55 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

