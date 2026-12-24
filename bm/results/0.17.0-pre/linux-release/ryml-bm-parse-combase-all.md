## parse benchmark: combase

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-combase-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-combase-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: combase

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-combase-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-combase-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-combase: MB/s](./ryml-bm-parse-combase-all-mega_bytes_per_second.png)](./ryml-bm-parse-combase-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-combase: CPU time](./ryml-bm-parse-combase-all-cpu_time_ms.png)](./ryml-bm-parse-combase-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: combase                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  297.95 |  28.56x | 2755.93% |        492.41 |       0.04x |     -96.50% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  198.55 |  19.03x | 1803.14% |        738.93 |       0.05x |     -94.75% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  297.31 |  28.50x | 2749.83% |        493.46 |       0.04x |     -96.49% |
| ryml_yaml_ievt_resize_inplace_reuse              |  292.88 |  28.07x | 2707.33% |        500.93 |       0.04x |     -96.44% |
| ryml_yaml_ievt_resize_inplace_reserve            |  294.28 |  28.21x | 2720.74% |        498.55 |       0.04x |     -96.45% |
| ryml_yaml_ievt_resize_inplace                    |  293.29 |  28.11x | 2711.25% |        500.24 |       0.04x |     -96.44% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  323.08 |  30.97x | 2996.76% |        454.12 |       0.03x |     -96.77% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  161.33 |  15.46x | 1446.35% |        909.43 |       0.06x |     -93.53% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  323.04 |  30.96x | 2996.41% |        454.17 |       0.03x |     -96.77% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  317.60 |  30.44x | 2944.27% |        461.95 |       0.03x |     -96.72% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  313.62 |  30.06x | 2906.12% |        467.81 |       0.03x |     -96.67% |
| ryml_yaml_ievt_noresize_inplace                  |  159.01 |  15.24x | 1424.19% |        922.65 |       0.07x |     -93.44% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  285.63 |  27.38x | 2637.82% |        513.65 |       0.04x |     -96.35% |
| ryml_yaml_tree_inplace_nofilter                  |  247.43 |  23.72x | 2271.69% |        592.95 |       0.04x |     -95.78% |
| ryml_yaml_tree_inplace_reuse_reserve             |  249.79 |  23.94x | 2294.33% |        587.34 |       0.04x |     -95.82% |
| ryml_yaml_tree_inplace_reuse                     |  296.08 |  28.38x | 2738.02% |        495.52 |       0.04x |     -96.48% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  291.16 |  27.91x | 2690.83% |        503.90 |       0.04x |     -96.42% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  285.27 |  27.34x | 2634.33% |        514.31 |       0.04x |     -96.34% |
| ryml_yaml_tree_inplace_reserve                   |  278.07 |  26.65x | 2565.32% |        527.62 |       0.04x |     -96.25% |
| ryml_yaml_tree_inplace                           |  233.40 |  22.37x | 2137.19% |        628.60 |       0.04x |     -95.53% |
| ryml_yaml_tree_arena_nofilter_reserve            |  255.34 |  24.47x | 2347.50% |        574.58 |       0.04x |     -95.91% |
| ryml_yaml_tree_arena_nofilter                    |  219.33 |  21.02x | 2002.31% |        668.92 |       0.05x |     -95.24% |
| ryml_yaml_tree_arena_reuse_reserve               |  275.51 |  26.41x | 2540.84% |        532.51 |       0.04x |     -96.21% |
| ryml_yaml_tree_arena_reuse                       |  284.78 |  27.30x | 2629.64% |        515.19 |       0.04x |     -96.34% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  282.31 |  27.06x | 2606.00% |        519.69 |       0.04x |     -96.30% |
| ryml_yaml_tree_arena_reuse_nofilter              |  214.19 |  20.53x | 1953.09% |        684.96 |       0.05x |     -95.13% |
| ryml_yaml_tree_arena_reserve                     |  253.34 |  24.28x | 2328.33% |        579.12 |       0.04x |     -95.88% |
| ryml_yaml_tree_arena                             |  217.19 |  20.82x | 1981.80% |        675.52 |       0.05x |     -95.20% |
| libyaml_arena                                    |   78.06 |   7.48x |  648.25% |       1879.43 |       0.13x |     -86.64% |
| libyaml_arena_reuse                              |   78.60 |   7.53x |  653.36% |       1866.68 |       0.13x |     -86.73% |
| libfyaml_arena                                   |   39.28 |   3.77x |  276.53% |       3734.83 |       0.27x |     -73.44% |
| yamlcpp_arena                                    |   10.43 |   1.00x |    0.00% |      14062.88 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

