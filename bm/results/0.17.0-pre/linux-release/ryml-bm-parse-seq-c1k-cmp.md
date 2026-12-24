## parse benchmark: seq-c1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-c1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-c1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-c1k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-c1k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-c1k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c1k: MB/s](./ryml-bm-parse-seq-c1k-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-c1k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c1k: CPU time](./ryml-bm-parse-seq-c1k-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-c1k-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: seq-c1k                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  492.94 |  33.59x | 3259.00% |          1.67 |       0.03x |     -97.02% |
| ryml.ievt_noresize  |  494.87 |  33.72x | 3272.12% |          1.66 |       0.03x |     -97.03% |
| ryml.tree           |  482.98 |  32.91x | 3191.07% |          1.70 |       0.03x |     -96.96% |
| libyaml_arena       |  101.04 |   6.89x |  588.53% |          8.13 |       0.15x |     -85.48% |
| libyaml_arena_reuse |  101.21 |   6.90x |  589.69% |          8.12 |       0.14x |     -85.50% |
| libfyaml_arena      |  200.56 |  13.67x | 1266.68% |          4.10 |       0.07x |     -92.68% |
| yamlcpp_arena       |   14.68 |   1.00x |    0.00% |         55.99 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

