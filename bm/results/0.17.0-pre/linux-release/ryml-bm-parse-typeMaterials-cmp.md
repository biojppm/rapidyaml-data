## parse benchmark: typeMaterials

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-typeMaterials-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-typeMaterials-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: typeMaterials

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-typeMaterials-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-typeMaterials-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeMaterials: MB/s](./ryml-bm-parse-typeMaterials-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-typeMaterials-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeMaterials: CPU time](./ryml-bm-parse-typeMaterials-cmp-cpu_time_ms.png)](./ryml-bm-parse-typeMaterials-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                 parse benchmark: typeMaterials                                 |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  175.61 |  30.90x | 2989.84% |         11.40 |       0.03x |     -96.76% |
| ryml.ievt_noresize  |  185.62 |  32.66x | 3165.97% |         10.78 |       0.03x |     -96.94% |
| ryml.tree           |  164.22 |  28.89x | 2789.46% |         12.19 |       0.03x |     -96.54% |
| libyaml_arena       |   40.04 |   7.04x |  604.42% |         49.99 |       0.14x |     -85.80% |
| libyaml_arena_reuse |   50.92 |   8.96x |  796.00% |         39.30 |       0.11x |     -88.84% |
| libfyaml_arena      |    0.61 |   0.11x |  -89.23% |       3271.39 |       9.29x |     828.93% |
| yamlcpp_arena       |    5.68 |   1.00x |    0.00% |        352.17 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

