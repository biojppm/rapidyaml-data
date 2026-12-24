## parse benchmark: mid-text

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-mid-text-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-mid-text-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: mid-text

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-mid-text-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-mid-text-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-text: MB/s](./ryml-bm-parse-mid-text-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-mid-text-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-text: CPU time](./ryml-bm-parse-mid-text-cmp-cpu_time_ms.png)](./ryml-bm-parse-mid-text-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: mid-text                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  239.49 |  31.43x | 3043.42% |          2.67 |       0.03x |     -96.82% |
| ryml.ievt_noresize  |  255.59 |  33.55x | 3254.66% |          2.50 |       0.03x |     -97.02% |
| ryml.tree           |  241.16 |  31.65x | 3065.26% |          2.65 |       0.03x |     -96.84% |
| libyaml_arena       |   51.41 |   6.75x |  574.82% |         12.43 |       0.15x |     -85.18% |
| libyaml_arena_reuse |   59.62 |   7.83x |  682.50% |         10.72 |       0.13x |     -87.22% |
| libfyaml_arena      |    0.08 |   0.01x |  -98.98% |       8187.50 |      97.57x |    9657.45% |
| yamlcpp_arena       |    7.62 |   1.00x |    0.00% |         83.91 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

