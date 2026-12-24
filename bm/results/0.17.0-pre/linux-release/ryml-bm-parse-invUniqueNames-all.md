## parse benchmark: invUniqueNames

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-invUniqueNames-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-invUniqueNames-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: invUniqueNames

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-invUniqueNames-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-invUniqueNames-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invUniqueNames: MB/s](./ryml-bm-parse-invUniqueNames-all-mega_bytes_per_second.png)](./ryml-bm-parse-invUniqueNames-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invUniqueNames: CPU time](./ryml-bm-parse-invUniqueNames-all-cpu_time_ms.png)](./ryml-bm-parse-invUniqueNames-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                               parse benchmark: invUniqueNames                                               |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  195.91 |  31.69x | 3069.22% |        124.68 |       0.03x |     -96.84% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  107.20 |  17.34x | 1634.22% |        227.85 |       0.06x |     -94.23% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  196.40 |  31.77x | 3077.20% |        124.37 |       0.03x |     -96.85% |
| ryml_yaml_ievt_resize_inplace_reuse              |  198.30 |  32.08x | 3107.88% |        123.18 |       0.03x |     -96.88% |
| ryml_yaml_ievt_resize_inplace_reserve            |  198.33 |  32.08x | 3108.46% |        123.16 |       0.03x |     -96.88% |
| ryml_yaml_ievt_resize_inplace                    |  108.25 |  17.51x | 1651.23% |        225.64 |       0.06x |     -94.29% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  210.22 |  34.01x | 3300.74% |        116.19 |       0.03x |     -97.06% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   79.53 |  12.87x | 1186.58% |        307.13 |       0.08x |     -92.23% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  210.33 |  34.03x | 3302.57% |        116.13 |       0.03x |     -97.06% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  211.56 |  34.23x | 3322.53% |        115.45 |       0.03x |     -97.08% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  210.30 |  34.02x | 3302.15% |        116.15 |       0.03x |     -97.06% |
| ryml_yaml_ievt_noresize_inplace                  |  105.98 |  17.14x | 1614.48% |        230.48 |       0.06x |     -94.17% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  174.55 |  28.24x | 2723.67% |        139.94 |       0.04x |     -96.46% |
| ryml_yaml_tree_inplace_nofilter                  |  161.95 |  26.20x | 2519.84% |        150.83 |       0.04x |     -96.18% |
| ryml_yaml_tree_inplace_reuse_reserve             |  188.42 |  30.48x | 2948.12% |        129.64 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace_reuse                     |  188.13 |  30.44x | 2943.51% |        129.83 |       0.03x |     -96.71% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  188.23 |  30.45x | 2945.06% |        129.77 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  188.16 |  30.44x | 2943.84% |        129.82 |       0.03x |     -96.71% |
| ryml_yaml_tree_inplace_reserve                   |  168.71 |  27.29x | 2629.31% |        144.78 |       0.04x |     -96.34% |
| ryml_yaml_tree_inplace                           |  133.77 |  21.64x | 2064.07% |        182.59 |       0.05x |     -95.38% |
| ryml_yaml_tree_arena_nofilter_reserve            |  166.74 |  26.97x | 2597.36% |        146.49 |       0.04x |     -96.29% |
| ryml_yaml_tree_arena_nofilter                    |  131.26 |  21.23x | 2023.39% |        186.09 |       0.05x |     -95.29% |
| ryml_yaml_tree_arena_reuse_reserve               |  184.58 |  29.86x | 2885.96% |        132.33 |       0.03x |     -96.65% |
| ryml_yaml_tree_arena_reuse                       |  184.95 |  29.92x | 2891.99% |        132.07 |       0.03x |     -96.66% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  185.33 |  29.98x | 2898.16% |        131.80 |       0.03x |     -96.66% |
| ryml_yaml_tree_arena_reuse_nofilter              |  131.18 |  21.22x | 2022.10% |        186.21 |       0.05x |     -95.29% |
| ryml_yaml_tree_arena_reserve                     |  169.38 |  27.40x | 2640.14% |        144.21 |       0.04x |     -96.35% |
| ryml_yaml_tree_arena                             |  133.28 |  21.56x | 2056.16% |        183.26 |       0.05x |     -95.36% |
| libyaml_arena                                    |   41.17 |   6.66x |  565.98% |        593.33 |       0.15x |     -84.98% |
| libyaml_arena_reuse                              |   42.07 |   6.81x |  580.65% |        580.54 |       0.15x |     -85.31% |
| libfyaml_arena                                   |   20.94 |   3.39x |  238.80% |       1166.32 |       0.30x |     -70.48% |
| yamlcpp_arena                                    |    6.18 |   1.00x |    0.00% |       3951.46 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

