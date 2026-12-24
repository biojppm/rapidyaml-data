## parse benchmark: seq-c4k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-c4k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-c4k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-c4k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-c4k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-c4k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c4k: MB/s](./ryml-bm-parse-seq-c4k-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-c4k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c4k: CPU time](./ryml-bm-parse-seq-c4k-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-c4k-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: seq-c4k                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  496.65 |  33.60x | 3259.78% |          1.65 |       0.03x |     -97.02% |
| ryml.ievt_noresize  |  502.21 |  33.97x | 3297.42% |          1.63 |       0.03x |     -97.06% |
| ryml.tree           |  497.86 |  33.68x | 3267.97% |          1.65 |       0.03x |     -97.03% |
| libyaml_arena       |  104.58 |   7.07x |  607.49% |          7.84 |       0.14x |     -85.87% |
| libyaml_arena_reuse |  104.53 |   7.07x |  607.16% |          7.84 |       0.14x |     -85.86% |
| libfyaml_arena      |  209.09 |  14.14x | 1314.46% |          3.92 |       0.07x |     -92.93% |
| yamlcpp_arena       |   14.78 |   1.00x |    0.00% |         55.46 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

