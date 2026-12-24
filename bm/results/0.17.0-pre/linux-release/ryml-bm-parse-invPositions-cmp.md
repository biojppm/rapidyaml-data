## parse benchmark: invPositions

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-invPositions-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-invPositions-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: invPositions

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-invPositions-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-invPositions-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invPositions: MB/s](./ryml-bm-parse-invPositions-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-invPositions-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invPositions: CPU time](./ryml-bm-parse-invPositions-cmp-cpu_time_ms.png)](./ryml-bm-parse-invPositions-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                 parse benchmark: invPositions                                  |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  188.57 |  30.84x | 2983.78% |        236.80 |       0.03x |     -96.76% |
| ryml.ievt_noresize  |  204.86 |  33.50x | 3250.24% |        217.97 |       0.03x |     -97.02% |
| ryml.tree           |  184.61 |  30.19x | 2919.01% |        241.88 |       0.03x |     -96.69% |
| libyaml_arena       |   40.54 |   6.63x |  562.99% |       1101.43 |       0.15x |     -84.92% |
| libyaml_arena_reuse |   42.41 |   6.94x |  593.63% |       1052.78 |       0.14x |     -85.58% |
| libfyaml_arena      |   20.14 |   3.29x |  229.40% |       2216.89 |       0.30x |     -69.64% |
| yamlcpp_arena       |    6.11 |   1.00x |    0.00% |       7302.41 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

